#!/usr/bin/env python3
"""
Proactive Agents Configuration System - Refactored
Nespresso Triple AAA - Automated Agent Management

This system configures and manages proactive agents that work automatically
to maintain, optimize, and improve the project continuously.
"""

import os
import json
from agents import ProactiveAgentManager


def main():
    """Main entry point for proactive agents"""
    import argparse
    
    parser = argparse.ArgumentParser(description='Nespresso Proactive Agents Manager')
    parser.add_argument('--project-root', default='.', help='Project root directory')
    parser.add_argument('--run-once', action='store_true', help='Run all agents once and exit')
    parser.add_argument('--setup-only', action='store_true', help='Setup schedules but do not start')
    parser.add_argument('--status', action='store_true', help='Show agent status and exit')
    
    args = parser.parse_args()
    
    # Initialize agent manager
    project_root = os.path.abspath(args.project_root)
    manager = ProactiveAgentManager(project_root)
    
    if args.status:
        status = manager.get_agent_status()
        print(json.dumps(status, indent=2))
        return
    
    if args.run_once:
        print("🚀 Running all proactive agents once...")
        results = manager.trigger_all_agents_once()
        print("\n✅ All agents completed!")
        return
    
    # Setup schedules
    manager.setup_schedules()
    
    if args.setup_only:
        print("✅ Agent schedules configured. Use --run-once to test or remove --setup-only to start scheduler.")
        return
    
    # Start continuous scheduler
    print("🔄 Starting continuous proactive agent scheduler...")
    print("Press Ctrl+C to stop")
    manager.run_scheduler()


if __name__ == "__main__":
    main()