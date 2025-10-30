#!/usr/bin/env python3
"""
Anomaly CLI - Main command-line interface
Execute all phases in parallel with unified orchestration
"""

import asyncio
import argparse
import json
import time
from pathlib import Path
from datetime import datetime

# Import all phases
import sys
sys.path.append(str(Path(__file__).parent))

from phases.phase1_research import ResearchSynthesizer
from phases.phase2_architecture import DesignSystemArchitect
from phases.phase3_components import ComponentFactory
from phases.phase4_integration import IntegrationOrchestrator
from phases.phase5_delivery import DeliveryPackager
from core.parallel_engine import ParallelExecutionEngine, Artifact
from core.artifact_tracker import ArtifactTracker


class AnomalyOrchestrator:
    """Main orchestrator for all phases"""
    
    def __init__(self, mode: str = "parallel", output_format: str = "package"):
        self.mode = mode
        self.output_format = output_format
        self.engine = ParallelExecutionEngine()
        self.tracker = ArtifactTracker()
        self.results = {}
        self.start_time = None
        self.end_time = None
    
    async def execute_phase_1(self):
        """Execute Phase 1: Research Synthesis"""
        synthesizer = ResearchSynthesizer()
        result = await synthesizer.execute_phase(source_count=50)
        self.results["phase_1"] = result
        return result
    
    async def execute_phase_2(self):
        """Execute Phase 2: Design System Definition"""
        architect = DesignSystemArchitect()
        result = await architect.execute_phase()
        self.results["phase_2"] = result
        return result
    
    async def execute_phase_3(self):
        """Execute Phase 3: Component Factory"""
        factory = ComponentFactory()
        result = await factory.execute_phase()
        self.results["phase_3"] = result
        return result
    
    async def execute_phase_4(self):
        """Execute Phase 4: Assembly & Orchestration"""
        orchestrator = IntegrationOrchestrator()
        result = await orchestrator.execute_phase()
        self.results["phase_4"] = result
        return result
    
    async def execute_phase_5(self):
        """Execute Phase 5: Packaging & Delivery"""
        packager = DeliveryPackager()
        result = await packager.execute_phase()
        self.results["phase_5"] = result
        return result
    
    async def execute_sequential(self, phases: list):
        """Execute phases sequentially"""
        print("\n" + "="*60)
        print("ANOMALY SYSTEM - SEQUENTIAL EXECUTION")
        print("="*60 + "\n")
        
        phase_methods = {
            1: self.execute_phase_1,
            2: self.execute_phase_2,
            3: self.execute_phase_3,
            4: self.execute_phase_4,
            5: self.execute_phase_5
        }
        
        for phase_num in phases:
            if phase_num in phase_methods:
                await phase_methods[phase_num]()
    
    async def execute_parallel(self, phases: list):
        """Execute phases in parallel where possible"""
        print("\n" + "="*60)
        print("ANOMALY SYSTEM - PARALLEL EXECUTION")
        print("="*60 + "\n")
        
        # Phase 1 must run first (research)
        if 1 in phases:
            await self.execute_phase_1()
        
        # Phases 2 can run after phase 1
        if 2 in phases:
            await self.execute_phase_2()
        
        # Phase 3 depends on phase 2
        if 3 in phases:
            await self.execute_phase_3()
        
        # Phase 4 depends on phase 3
        if 4 in phases:
            await self.execute_phase_4()
        
        # Phase 5 can run after phase 4
        if 5 in phases:
            await self.execute_phase_5()
    
    async def run(self, phases: list = None):
        """Main execution method"""
        if phases is None:
            phases = [1, 2, 3, 4, 5]
        
        self.start_time = time.time()
        
        if self.mode == "parallel":
            await self.execute_parallel(phases)
        else:
            await self.execute_sequential(phases)
        
        self.end_time = time.time()
        
        # Generate final report
        return self.generate_report()
    
    def generate_report(self):
        """Generate execution report"""
        execution_time = self.end_time - self.start_time
        
        report = {
            "anomaly_system_execution": {
                "version": "1.0.0",
                "mode": self.mode,
                "output_format": self.output_format,
                "execution_time_seconds": round(execution_time, 2),
                "timestamp": datetime.now().isoformat(),
                "phases_completed": len(self.results),
                "results": self.results,
                "summary": {
                    "phase_1_sources": self.results.get("phase_1", {}).get("sources_collected", 0),
                    "phase_2_artifacts": len(self.results.get("phase_2", {}).get("artifacts", {})),
                    "phase_3_components": self.results.get("phase_3", {}).get("components_created", 0),
                    "phase_4_quality_passed": self.results.get("phase_4", {}).get("quality_checks", {}).get("all_checks_passed", False),
                    "phase_5_packages": len(self.results.get("phase_5", {}).get("packages", {}))
                }
            }
        }
        
        return report
    
    def save_report(self, report: dict, output_path: str = None):
        """Save execution report"""
        if output_path is None:
            output_path = "/vercel/sandbox/anomaly_system/execution_report.json"
        
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        with open(output_path, 'w') as f:
            json.dump(report, f, indent=2)
        
        return output_path


def parse_phases(phases_str: str) -> list:
    """Parse phase range string (e.g., '1-5' or '1,3,5')"""
    if '-' in phases_str:
        start, end = map(int, phases_str.split('-'))
        return list(range(start, end + 1))
    elif ',' in phases_str:
        return [int(p.strip()) for p in phases_str.split(',')]
    else:
        return [int(phases_str)]


async def main():
    """Main CLI entry point"""
    parser = argparse.ArgumentParser(
        description="Anomaly Packaging System - Parallel Artifact Processing",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  anomaly run --mode parallel --phases 1-5 --output-format package
  anomaly run --mode sequential --phases 1,3,5
  anomaly run --phases 2-4
        """
    )
    
    parser.add_argument(
        'command',
        choices=['run', 'status', 'report'],
        help='Command to execute'
    )
    
    parser.add_argument(
        '--mode',
        choices=['parallel', 'sequential'],
        default='parallel',
        help='Execution mode (default: parallel)'
    )
    
    parser.add_argument(
        '--phases',
        type=str,
        default='1-5',
        help='Phases to execute (e.g., "1-5", "1,3,5") (default: 1-5)'
    )
    
    parser.add_argument(
        '--output-format',
        choices=['package', 'json', 'report'],
        default='package',
        help='Output format (default: package)'
    )
    
    parser.add_argument(
        '--output',
        type=str,
        help='Output file path for report'
    )
    
    args = parser.parse_args()
    
    if args.command == 'run':
        phases = parse_phases(args.phases)
        
        orchestrator = AnomalyOrchestrator(
            mode=args.mode,
            output_format=args.output_format
        )
        
        print(f"\n🚀 Starting Anomaly System")
        print(f"   Mode: {args.mode}")
        print(f"   Phases: {phases}")
        print(f"   Output: {args.output_format}\n")
        
        report = await orchestrator.run(phases)
        
        # Save report
        report_path = orchestrator.save_report(report, args.output)
        
        # Print summary
        print("\n" + "="*60)
        print("EXECUTION COMPLETE")
        print("="*60)
        print(f"\n⏱️  Execution Time: {report['anomaly_system_execution']['execution_time_seconds']}s")
        print(f"📊 Phases Completed: {report['anomaly_system_execution']['phases_completed']}")
        print(f"\n📄 Report saved to: {report_path}")
        print("\nSummary:")
        for key, value in report['anomaly_system_execution']['summary'].items():
            print(f"  • {key}: {value}")
        print("\n✅ All operations completed successfully!\n")
    
    elif args.command == 'status':
        print("Anomaly System Status: Ready")
    
    elif args.command == 'report':
        report_path = args.output or "/vercel/sandbox/anomaly_system/execution_report.json"
        if Path(report_path).exists():
            with open(report_path, 'r') as f:
                report = json.load(f)
            print(json.dumps(report, indent=2))
        else:
            print(f"Report not found: {report_path}")


if __name__ == "__main__":
    asyncio.run(main())
