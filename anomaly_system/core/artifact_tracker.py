#!/usr/bin/env python3
"""
Artifact State Tracking System
Manages versioning, history, and state for all artifacts
"""

import json
import hashlib
from typing import Dict, List, Optional
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
import sqlite3


@dataclass
class ArtifactVersion:
    """Represents a version of an artifact"""
    version: str
    timestamp: str
    checksum: str
    content: str
    author: str
    message: str


@dataclass
class ArtifactHistory:
    """Git-like history for artifacts"""
    artifact_id: str
    versions: List[ArtifactVersion] = field(default_factory=list)
    current_version: str = "0.0.0"
    
    def add_version(self, content: str, author: str, message: str):
        """Add new version to history"""
        # Increment version
        major, minor, patch = map(int, self.current_version.split('.'))
        patch += 1
        new_version = f"{major}.{minor}.{patch}"
        
        # Create version entry
        version = ArtifactVersion(
            version=new_version,
            timestamp=datetime.now().isoformat(),
            checksum=hashlib.sha256(content.encode()).hexdigest(),
            content=content,
            author=author,
            message=message
        )
        
        self.versions.append(version)
        self.current_version = new_version
        return version
    
    def get_version(self, version: str) -> Optional[ArtifactVersion]:
        """Get specific version"""
        for v in self.versions:
            if v.version == version:
                return v
        return None
    
    def rollback(self, version: str) -> bool:
        """Rollback to specific version"""
        target = self.get_version(version)
        if target:
            self.current_version = version
            return True
        return False


class ArtifactDatabase:
    """SQLite database for artifact persistence"""
    
    def __init__(self, db_path: str = "/vercel/sandbox/anomaly_system/data/artifacts.db"):
        self.db_path = db_path
        Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(db_path)
        self._init_schema()
    
    def _init_schema(self):
        """Initialize database schema"""
        cursor = self.conn.cursor()
        
        # Artifacts table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS artifacts (
                id TEXT PRIMARY KEY,
                type TEXT NOT NULL,
                status TEXT NOT NULL,
                current_version TEXT NOT NULL,
                created_at TEXT NOT NULL,
                updated_at TEXT NOT NULL
            )
        """)
        
        # Versions table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS versions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                artifact_id TEXT NOT NULL,
                version TEXT NOT NULL,
                timestamp TEXT NOT NULL,
                checksum TEXT NOT NULL,
                content TEXT NOT NULL,
                author TEXT NOT NULL,
                message TEXT NOT NULL,
                FOREIGN KEY (artifact_id) REFERENCES artifacts(id)
            )
        """)
        
        # Dependencies table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS dependencies (
                artifact_id TEXT NOT NULL,
                depends_on TEXT NOT NULL,
                PRIMARY KEY (artifact_id, depends_on),
                FOREIGN KEY (artifact_id) REFERENCES artifacts(id),
                FOREIGN KEY (depends_on) REFERENCES artifacts(id)
            )
        """)
        
        self.conn.commit()
    
    def save_artifact(self, artifact_id: str, artifact_type: str, status: str, version: str):
        """Save or update artifact"""
        cursor = self.conn.cursor()
        now = datetime.now().isoformat()
        
        cursor.execute("""
            INSERT OR REPLACE INTO artifacts (id, type, status, current_version, created_at, updated_at)
            VALUES (?, ?, ?, ?, COALESCE((SELECT created_at FROM artifacts WHERE id = ?), ?), ?)
        """, (artifact_id, artifact_type, status, version, artifact_id, now, now))
        
        self.conn.commit()
    
    def save_version(self, artifact_id: str, version: ArtifactVersion):
        """Save artifact version"""
        cursor = self.conn.cursor()
        
        cursor.execute("""
            INSERT INTO versions (artifact_id, version, timestamp, checksum, content, author, message)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (artifact_id, version.version, version.timestamp, version.checksum, 
              version.content, version.author, version.message))
        
        self.conn.commit()
    
    def get_artifact_history(self, artifact_id: str) -> ArtifactHistory:
        """Get full history of artifact"""
        cursor = self.conn.cursor()
        
        cursor.execute("""
            SELECT version, timestamp, checksum, content, author, message
            FROM versions
            WHERE artifact_id = ?
            ORDER BY timestamp ASC
        """, (artifact_id,))
        
        versions = []
        for row in cursor.fetchall():
            versions.append(ArtifactVersion(*row))
        
        history = ArtifactHistory(artifact_id=artifact_id, versions=versions)
        if versions:
            history.current_version = versions[-1].version
        
        return history
    
    def close(self):
        """Close database connection"""
        self.conn.close()


class ArtifactTracker:
    """Main artifact tracking system"""
    
    def __init__(self, db_path: str = None):
        self.db = ArtifactDatabase(db_path) if db_path else ArtifactDatabase()
        self.histories: Dict[str, ArtifactHistory] = {}
    
    def track_artifact(self, artifact_id: str, artifact_type: str, status: str = "pending"):
        """Start tracking new artifact"""
        if artifact_id not in self.histories:
            self.histories[artifact_id] = ArtifactHistory(artifact_id=artifact_id)
        
        self.db.save_artifact(artifact_id, artifact_type, status, "0.0.0")
    
    def commit_change(self, artifact_id: str, content: str, author: str, message: str):
        """Commit change to artifact (like git commit)"""
        if artifact_id not in self.histories:
            raise ValueError(f"Artifact {artifact_id} not tracked")
        
        history = self.histories[artifact_id]
        version = history.add_version(content, author, message)
        
        # Save to database
        self.db.save_version(artifact_id, version)
        self.db.save_artifact(artifact_id, "unknown", "completed", version.version)
        
        return version
    
    def get_history(self, artifact_id: str) -> ArtifactHistory:
        """Get artifact history"""
        if artifact_id in self.histories:
            return self.histories[artifact_id]
        
        # Load from database
        history = self.db.get_artifact_history(artifact_id)
        self.histories[artifact_id] = history
        return history
    
    def diff(self, artifact_id: str, version1: str, version2: str) -> dict:
        """Compare two versions"""
        history = self.get_history(artifact_id)
        v1 = history.get_version(version1)
        v2 = history.get_version(version2)
        
        if not v1 or not v2:
            return {"error": "Version not found"}
        
        return {
            "artifact_id": artifact_id,
            "version1": version1,
            "version2": version2,
            "checksum_changed": v1.checksum != v2.checksum,
            "content_v1": v1.content,
            "content_v2": v2.content
        }
    
    def rollback(self, artifact_id: str, version: str) -> bool:
        """Rollback artifact to specific version"""
        history = self.get_history(artifact_id)
        return history.rollback(version)
    
    def get_all_artifacts(self) -> List[str]:
        """Get list of all tracked artifacts"""
        return list(self.histories.keys())
    
    def export_state(self, output_path: str):
        """Export current state to JSON"""
        state = {
            "artifacts": {},
            "timestamp": datetime.now().isoformat()
        }
        
        for artifact_id, history in self.histories.items():
            state["artifacts"][artifact_id] = {
                "current_version": history.current_version,
                "versions": [
                    {
                        "version": v.version,
                        "timestamp": v.timestamp,
                        "checksum": v.checksum,
                        "author": v.author,
                        "message": v.message
                    }
                    for v in history.versions
                ]
            }
        
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, 'w') as f:
            json.dump(state, f, indent=2)
    
    def close(self):
        """Close tracker and database"""
        self.db.close()


# Example usage
if __name__ == "__main__":
    tracker = ArtifactTracker()
    
    # Track new artifact
    tracker.track_artifact("hero_component", "component", "pending")
    
    # Commit changes
    v1 = tracker.commit_change(
        "hero_component",
        "const Hero = () => <div>Hello</div>",
        "system",
        "Initial component creation"
    )
    print(f"Created version: {v1.version}")
    
    v2 = tracker.commit_change(
        "hero_component",
        "const Hero = () => <div>Hello World!</div>",
        "system",
        "Updated text"
    )
    print(f"Created version: {v2.version}")
    
    # Get history
    history = tracker.get_history("hero_component")
    print(f"Current version: {history.current_version}")
    print(f"Total versions: {len(history.versions)}")
    
    # Diff versions
    diff = tracker.diff("hero_component", "0.0.1", "0.0.2")
    print(f"Checksum changed: {diff['checksum_changed']}")
    
    # Export state
    tracker.export_state("/vercel/sandbox/anomaly_system/data/state_export.json")
    
    tracker.close()
