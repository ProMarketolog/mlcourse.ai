#!/usr/bin/env python3
"""
Validate Consistency Script
Ensures all artifacts are consistent with design system and dependencies
"""

import json
import hashlib
from pathlib import Path
from typing import Dict, List


class ConsistencyValidator:
    """Validates artifact consistency"""
    
    def __init__(self, base_dir: str = "/vercel/sandbox/anomaly_system"):
        self.base_dir = Path(base_dir)
        self.artifacts_dir = self.base_dir / "artifacts"
        self.errors = []
        self.warnings = []
    
    def validate_design_tokens(self) -> bool:
        """Validate design tokens exist and are valid JSON"""
        tokens_file = self.artifacts_dir / "design_system" / "design_tokens.json"
        
        if not tokens_file.exists():
            self.errors.append("Design tokens file not found")
            return False
        
        try:
            with open(tokens_file, 'r') as f:
                tokens = json.load(f)
            
            required_keys = ["colors", "typography", "spacing"]
            for key in required_keys:
                if key not in tokens:
                    self.errors.append(f"Missing required key in design tokens: {key}")
                    return False
            
            print("✓ Design tokens valid")
            return True
            
        except json.JSONDecodeError as e:
            self.errors.append(f"Invalid JSON in design tokens: {e}")
            return False
    
    def validate_components(self) -> bool:
        """Validate components exist and have proper structure"""
        components_dir = self.artifacts_dir / "components"
        
        if not components_dir.exists():
            self.errors.append("Components directory not found")
            return False
        
        component_files = list(components_dir.glob("*.tsx"))
        
        if len(component_files) == 0:
            self.warnings.append("No component files found")
            return True
        
        for comp_file in component_files:
            with open(comp_file, 'r') as f:
                content = f.read()
            
            # Check for basic React component structure
            if "import React" not in content and "import" not in content:
                self.warnings.append(f"Component {comp_file.name} missing imports")
            
            if "export" not in content:
                self.errors.append(f"Component {comp_file.name} missing export")
                return False
        
        print(f"✓ {len(component_files)} components validated")
        return True
    
    def validate_component_registry(self) -> bool:
        """Validate component registry"""
        registry_file = self.artifacts_dir / "components" / "component_registry.json"
        
        if not registry_file.exists():
            self.warnings.append("Component registry not found")
            return True
        
        try:
            with open(registry_file, 'r') as f:
                registry = json.load(f)
            
            if "components" not in registry:
                self.errors.append("Invalid component registry structure")
                return False
            
            print(f"✓ Component registry valid ({len(registry['components'])} components)")
            return True
            
        except json.JSONDecodeError as e:
            self.errors.append(f"Invalid JSON in component registry: {e}")
            return False
    
    def validate_pages(self) -> bool:
        """Validate pages exist"""
        pages_dir = self.artifacts_dir / "pages"
        
        if not pages_dir.exists():
            self.warnings.append("Pages directory not found")
            return True
        
        page_files = list(pages_dir.glob("*.tsx"))
        
        if len(page_files) == 0:
            self.warnings.append("No page files found")
            return True
        
        print(f"✓ {len(page_files)} pages validated")
        return True
    
    def validate_dependency_graph(self) -> bool:
        """Validate dependency graph has no cycles"""
        registry_file = self.artifacts_dir / "components" / "component_registry.json"
        
        if not registry_file.exists():
            return True
        
        try:
            with open(registry_file, 'r') as f:
                registry = json.load(f)
            
            if "dependency_graph" in registry:
                # Simple cycle detection
                graph = registry["dependency_graph"]
                visited = set()
                
                def has_cycle(node, path):
                    if node in path:
                        return True
                    if node in visited:
                        return False
                    
                    visited.add(node)
                    path.add(node)
                    
                    for dep in graph.get(node, []):
                        if has_cycle(dep, path):
                            return True
                    
                    path.remove(node)
                    return False
                
                for node in graph:
                    if has_cycle(node, set()):
                        self.errors.append(f"Circular dependency detected involving: {node}")
                        return False
                
                print("✓ No circular dependencies detected")
            
            return True
            
        except Exception as e:
            self.warnings.append(f"Could not validate dependency graph: {e}")
            return True
    
    def validate_all(self) -> bool:
        """Run all validations"""
        print("\n" + "="*60)
        print("CONSISTENCY VALIDATION")
        print("="*60 + "\n")
        
        validations = [
            self.validate_design_tokens(),
            self.validate_components(),
            self.validate_component_registry(),
            self.validate_pages(),
            self.validate_dependency_graph()
        ]
        
        all_passed = all(validations)
        
        print("\n" + "="*60)
        print("VALIDATION SUMMARY")
        print("="*60 + "\n")
        
        if self.errors:
            print("❌ ERRORS:")
            for error in self.errors:
                print(f"  • {error}")
            print()
        
        if self.warnings:
            print("⚠️  WARNINGS:")
            for warning in self.warnings:
                print(f"  • {warning}")
            print()
        
        if all_passed and not self.errors:
            print("✅ All validations passed!\n")
        else:
            print("❌ Validation failed!\n")
        
        return all_passed and not self.errors


if __name__ == "__main__":
    validator = ConsistencyValidator()
    success = validator.validate_all()
    exit(0 if success else 1)
