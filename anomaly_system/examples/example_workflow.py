#!/usr/bin/env python3
"""
Example Workflow
Demonstrates complete Anomaly System workflow
"""

import asyncio
import sys
from pathlib import Path

# Add parent directory to path
sys.path.append(str(Path(__file__).parent.parent))

from anomaly_cli import AnomalyOrchestrator


async def example_full_workflow():
    """Example: Run complete workflow (all 5 phases)"""
    print("\n" + "="*70)
    print("EXAMPLE 1: COMPLETE WORKFLOW (ALL PHASES)")
    print("="*70 + "\n")
    
    orchestrator = AnomalyOrchestrator(mode="parallel", output_format="package")
    report = await orchestrator.run(phases=[1, 2, 3, 4, 5])
    
    print("\n📊 Execution Report:")
    print(f"  • Execution Time: {report['anomaly_system_execution']['execution_time_seconds']}s")
    print(f"  • Phases Completed: {report['anomaly_system_execution']['phases_completed']}")
    print(f"  • Mode: {report['anomaly_system_execution']['mode']}")
    
    return report


async def example_design_only():
    """Example: Run only design system phase"""
    print("\n" + "="*70)
    print("EXAMPLE 2: DESIGN SYSTEM ONLY (PHASE 2)")
    print("="*70 + "\n")
    
    orchestrator = AnomalyOrchestrator(mode="parallel", output_format="json")
    report = await orchestrator.run(phases=[2])
    
    print("\n📊 Design System Created:")
    if "phase_2" in report["anomaly_system_execution"]["results"]:
        artifacts = report["anomaly_system_execution"]["results"]["phase_2"]["artifacts"]
        for name, path in artifacts.items():
            print(f"  • {name}: {path}")
    
    return report


async def example_components_only():
    """Example: Run component factory phase"""
    print("\n" + "="*70)
    print("EXAMPLE 3: COMPONENT FACTORY (PHASE 3)")
    print("="*70 + "\n")
    
    orchestrator = AnomalyOrchestrator(mode="parallel", output_format="json")
    report = await orchestrator.run(phases=[3])
    
    print("\n📊 Components Created:")
    if "phase_3" in report["anomaly_system_execution"]["results"]:
        components = report["anomaly_system_execution"]["results"]["phase_3"]["component_registry"]
        for comp in components:
            print(f"  • {comp}")
    
    return report


async def example_sequential_execution():
    """Example: Run phases sequentially instead of parallel"""
    print("\n" + "="*70)
    print("EXAMPLE 4: SEQUENTIAL EXECUTION")
    print("="*70 + "\n")
    
    orchestrator = AnomalyOrchestrator(mode="sequential", output_format="package")
    report = await orchestrator.run(phases=[1, 2, 3])
    
    print("\n📊 Sequential Execution Complete:")
    print(f"  • Total Time: {report['anomaly_system_execution']['execution_time_seconds']}s")
    
    return report


async def example_custom_phases():
    """Example: Run custom selection of phases"""
    print("\n" + "="*70)
    print("EXAMPLE 5: CUSTOM PHASE SELECTION (1, 3, 5)")
    print("="*70 + "\n")
    
    orchestrator = AnomalyOrchestrator(mode="parallel", output_format="package")
    report = await orchestrator.run(phases=[1, 3, 5])
    
    print("\n📊 Custom Phases Complete:")
    print(f"  • Phases Run: {list(report['anomaly_system_execution']['results'].keys())}")
    
    return report


async def run_all_examples():
    """Run all examples"""
    print("\n" + "="*70)
    print("ANOMALY SYSTEM - WORKFLOW EXAMPLES")
    print("="*70)
    
    examples = [
        ("Full Workflow", example_full_workflow),
        ("Design System Only", example_design_only),
        ("Component Factory", example_components_only),
        ("Sequential Execution", example_sequential_execution),
        ("Custom Phases", example_custom_phases)
    ]
    
    results = {}
    
    for name, example_func in examples:
        try:
            print(f"\n\n{'='*70}")
            print(f"Running: {name}")
            print('='*70)
            
            result = await example_func()
            results[name] = {
                "status": "success",
                "execution_time": result["anomaly_system_execution"]["execution_time_seconds"]
            }
            
        except Exception as e:
            print(f"\n❌ Error in {name}: {str(e)}")
            results[name] = {
                "status": "error",
                "error": str(e)
            }
    
    # Final summary
    print("\n\n" + "="*70)
    print("ALL EXAMPLES SUMMARY")
    print("="*70 + "\n")
    
    for name, result in results.items():
        status_icon = "✅" if result["status"] == "success" else "❌"
        print(f"{status_icon} {name}")
        if result["status"] == "success":
            print(f"   Time: {result['execution_time']}s")
        else:
            print(f"   Error: {result['error']}")
    
    print("\n" + "="*70)
    print("EXAMPLES COMPLETE")
    print("="*70 + "\n")


async def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(description="Anomaly System Workflow Examples")
    parser.add_argument(
        '--example',
        type=int,
        choices=[1, 2, 3, 4, 5],
        help='Run specific example (1-5), or run all if not specified'
    )
    
    args = parser.parse_args()
    
    if args.example:
        examples = {
            1: example_full_workflow,
            2: example_design_only,
            3: example_components_only,
            4: example_sequential_execution,
            5: example_custom_phases
        }
        await examples[args.example]()
    else:
        await run_all_examples()


if __name__ == "__main__":
    asyncio.run(main())
