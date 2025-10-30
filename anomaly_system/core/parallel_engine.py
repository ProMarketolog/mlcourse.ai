#!/usr/bin/env python3
"""
Anomaly Parallel Execution Engine
Executes operations concurrently with smart dependency resolution
"""

import asyncio
import json
import hashlib
from typing import Dict, List, Any, Set, Callable
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path


@dataclass
class Artifact:
    """Represents a single artifact in the system"""
    id: str
    type: str
    version: str
    status: str  # pending, in_progress, completed, reviewed
    dependencies: List[str]
    last_modified: str
    contributors: List[str]
    checksum: str
    content: Any = None
    
    def to_dict(self):
        return asdict(self)


class DependencyGraph:
    """Manages artifact dependencies using simple graph structure"""
    
    def __init__(self):
        self.nodes = {}  # node_id -> artifact
        self.edges = {}  # node_id -> list of dependent nodes
        self.reverse_edges = {}  # node_id -> list of dependencies
    
    def add_artifact(self, artifact: Artifact):
        """Add artifact to dependency graph"""
        self.nodes[artifact.id] = artifact
        self.reverse_edges[artifact.id] = artifact.dependencies
        
        # Build forward edges
        for dep_id in artifact.dependencies:
            if dep_id not in self.edges:
                self.edges[dep_id] = []
            self.edges[dep_id].append(artifact.id)
    
    def get_execution_groups(self) -> List[List[str]]:
        """Group independent operations for parallel execution"""
        # Topological sort with level grouping
        in_degree = {}
        for node in self.nodes:
            in_degree[node] = len(self.reverse_edges.get(node, []))
        
        groups = []
        processed = set()
        
        while len(processed) < len(self.nodes):
            # Find all nodes with no unprocessed dependencies
            current_group = []
            for node in self.nodes:
                if node in processed:
                    continue
                deps = set(self.reverse_edges.get(node, []))
                if deps.issubset(processed):
                    current_group.append(node)
            
            if current_group:
                groups.append(current_group)
                processed.update(current_group)
            else:
                # Circular dependency or error
                break
        
        return groups
    
    def validate(self) -> bool:
        """Check for circular dependencies using DFS"""
        visited = set()
        rec_stack = set()
        
        def has_cycle(node):
            visited.add(node)
            rec_stack.add(node)
            
            for neighbor in self.edges.get(node, []):
                if neighbor not in visited:
                    if has_cycle(neighbor):
                        return True
                elif neighbor in rec_stack:
                    return True
            
            rec_stack.remove(node)
            return False
        
        for node in self.nodes:
            if node not in visited:
                if has_cycle(node):
                    return False
        
        return True


class ConflictResolver:
    """Handles conflicts between parallel operations"""
    
    @staticmethod
    def resolve(artifacts: List[Artifact], conflict_type: str) -> Artifact:
        """
        Resolve conflicts based on type:
        - non_overlapping: Auto-merge
        - overlapping_styles: Design system wins
        - component_dependency: Propagate changes
        - manual: Require review
        """
        if conflict_type == "non_overlapping":
            return ConflictResolver._auto_merge(artifacts)
        elif conflict_type == "overlapping_styles":
            return ConflictResolver._design_system_wins(artifacts)
        elif conflict_type == "component_dependency":
            return ConflictResolver._propagate_changes(artifacts)
        else:
            return ConflictResolver._manual_review(artifacts)
    
    @staticmethod
    def _auto_merge(artifacts: List[Artifact]) -> Artifact:
        """Automatically merge non-conflicting changes"""
        base = artifacts[0]
        base.last_modified = datetime.now().isoformat()
        base.contributors = list(set(sum([a.contributors for a in artifacts], [])))
        return base
    
    @staticmethod
    def _design_system_wins(artifacts: List[Artifact]) -> Artifact:
        """Design system takes precedence"""
        design_artifacts = [a for a in artifacts if a.type == "design_tokens"]
        return design_artifacts[0] if design_artifacts else artifacts[0]
    
    @staticmethod
    def _propagate_changes(artifacts: List[Artifact]) -> Artifact:
        """Propagate dependency changes"""
        return artifacts[-1]  # Latest version
    
    @staticmethod
    def _manual_review(artifacts: List[Artifact]) -> Artifact:
        """Mark for manual review"""
        base = artifacts[0]
        base.status = "reviewed"
        return base


class ParallelExecutionEngine:
    """Main execution engine for parallel artifact processing"""
    
    def __init__(self, manifest_path: str = None):
        self.manifest_path = manifest_path or "/vercel/sandbox/anomaly_system/config/system_manifest.json"
        self.artifacts: Dict[str, Artifact] = {}
        self.dependency_graph = DependencyGraph()
        self.observers: List[Callable] = []
        
    def load_manifest(self):
        """Load system manifest"""
        if Path(self.manifest_path).exists():
            with open(self.manifest_path, 'r') as f:
                return json.load(f)
        return {}
    
    def save_manifest(self, manifest: dict):
        """Save system manifest"""
        Path(self.manifest_path).parent.mkdir(parents=True, exist_ok=True)
        with open(self.manifest_path, 'w') as f:
            json.dump(manifest, f, indent=2)
    
    def register_artifact(self, artifact: Artifact):
        """Register new artifact"""
        self.artifacts[artifact.id] = artifact
        self.dependency_graph.add_artifact(artifact)
        self._notify_observers("artifact_registered", artifact)
    
    def register_observer(self, callback: Callable):
        """Register observer for artifact updates"""
        self.observers.append(callback)
    
    def _notify_observers(self, event: str, artifact: Artifact):
        """Notify all observers of changes"""
        for observer in self.observers:
            observer(event, artifact)
    
    async def execute_artifact(self, artifact_id: str, operation: Callable):
        """Execute operation on single artifact"""
        artifact = self.artifacts.get(artifact_id)
        if not artifact:
            return None
        
        artifact.status = "in_progress"
        self._notify_observers("artifact_started", artifact)
        
        try:
            result = await operation(artifact)
            artifact.status = "completed"
            artifact.last_modified = datetime.now().isoformat()
            artifact.checksum = hashlib.sha256(
                json.dumps(artifact.to_dict()).encode()
            ).hexdigest()
            
            self._notify_observers("artifact_completed", artifact)
            return result
        except Exception as e:
            artifact.status = "error"
            self._notify_observers("artifact_error", artifact)
            raise e
    
    async def execute_parallel(self, operations: Dict[str, Callable]):
        """
        Execute operations in parallel with dependency resolution
        
        Args:
            operations: Dict mapping artifact_id to operation callable
        """
        # Validate dependency graph
        if not self.dependency_graph.validate():
            raise ValueError("Circular dependency detected!")
        
        # Get execution groups
        groups = self.dependency_graph.get_execution_groups()
        
        results = {}
        
        # Execute each group in parallel
        for group in groups:
            tasks = []
            for artifact_id in group:
                if artifact_id in operations:
                    task = self.execute_artifact(artifact_id, operations[artifact_id])
                    tasks.append((artifact_id, task))
            
            # Wait for all tasks in group to complete
            group_results = await asyncio.gather(*[t[1] for t in tasks])
            
            # Store results
            for (artifact_id, _), result in zip(tasks, group_results):
                results[artifact_id] = result
        
        return results
    
    def get_artifact_status(self) -> Dict[str, str]:
        """Get status of all artifacts"""
        return {
            artifact_id: artifact.status 
            for artifact_id, artifact in self.artifacts.items()
        }
    
    def generate_report(self) -> dict:
        """Generate execution report"""
        return {
            "total_artifacts": len(self.artifacts),
            "completed": sum(1 for a in self.artifacts.values() if a.status == "completed"),
            "in_progress": sum(1 for a in self.artifacts.values() if a.status == "in_progress"),
            "pending": sum(1 for a in self.artifacts.values() if a.status == "pending"),
            "artifacts": {aid: a.to_dict() for aid, a in self.artifacts.items()}
        }


# Example usage
async def main():
    engine = ParallelExecutionEngine()
    
    # Create sample artifacts
    design_tokens = Artifact(
        id="design_tokens",
        type="design_tokens",
        version="1.0.0",
        status="pending",
        dependencies=[],
        last_modified=datetime.now().isoformat(),
        contributors=["system"],
        checksum=""
    )
    
    component_hero = Artifact(
        id="hero_component",
        type="component",
        version="1.0.0",
        status="pending",
        dependencies=["design_tokens"],
        last_modified=datetime.now().isoformat(),
        contributors=["system"],
        checksum=""
    )
    
    component_features = Artifact(
        id="features_component",
        type="component",
        version="1.0.0",
        status="pending",
        dependencies=["design_tokens"],
        last_modified=datetime.now().isoformat(),
        contributors=["system"],
        checksum=""
    )
    
    # Register artifacts
    engine.register_artifact(design_tokens)
    engine.register_artifact(component_hero)
    engine.register_artifact(component_features)
    
    # Define operations
    async def create_design_tokens(artifact):
        await asyncio.sleep(1)  # Simulate work
        return {"colors": ["primary", "secondary"], "spacing": [4, 8, 16]}
    
    async def create_component(artifact):
        await asyncio.sleep(2)  # Simulate work
        return f"Component {artifact.id} created"
    
    operations = {
        "design_tokens": create_design_tokens,
        "hero_component": create_component,
        "features_component": create_component
    }
    
    # Execute in parallel
    results = await engine.execute_parallel(operations)
    
    # Generate report
    report = engine.generate_report()
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    asyncio.run(main())
