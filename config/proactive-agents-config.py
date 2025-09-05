#!/usr/bin/env python3
"""
Proactive Agents Configuration System
Nespresso Triple AAA - Automated Agent Management

This system configures and manages proactive agents that work automatically
to maintain, optimize, and improve the project continuously.
"""

import os
import sys
import json
import logging
import schedule
import time
from datetime import datetime, timedelta
from typing import Dict, List, Any
from pathlib import Path
import subprocess
import threading

# Add project root to path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

class ProactiveAgentManager:
    """Manages all proactive agents in the Nespresso project"""
    
    def __init__(self, project_root: str):
        self.project_root = Path(project_root)
        self.config_file = self.project_root / 'config' / 'agents-status.json'
        self.log_file = self.project_root / 'logs' / 'proactive-agents.log'
        self.logger = self._setup_logging()
        
        # Create logs directory if it doesn't exist
        self.log_file.parent.mkdir(exist_ok=True)
        
        # Initialize agent configurations
        self.agents_config = {
            "scanner": {
                "name": "Scanner Agent",
                "description": "Proactive code analysis and reconnaissance",
                "schedule": "daily",
                "enabled": True,
                "last_run": None,
                "triggers": ["file_changes", "new_commits", "daily_schedule"],
                "thresholds": {
                    "file_changes": 5,  # Trigger after 5 file changes
                    "lines_changed": 100  # Or 100+ lines changed
                }
            },
            "refactor": {
                "name": "Refactor Agent", 
                "description": "Automatic code organization and cleanup",
                "schedule": "weekly",
                "enabled": True,
                "last_run": None,
                "triggers": ["large_files", "code_smells", "weekly_schedule"],
                "thresholds": {
                    "file_size_lines": 500,  # Files over 500 lines
                    "complexity_score": 10   # High complexity files
                }
            },
            "auditor": {
                "name": "Auditor Agent",
                "description": "Continuous quality verification",
                "schedule": "hourly", 
                "enabled": True,
                "last_run": None,
                "triggers": ["post_changes", "daily_checks", "hourly_schedule"],
                "thresholds": {
                    "error_rate": 0.05,  # 5% error threshold
                    "test_coverage": 0.80  # 80% coverage minimum
                }
            },
            "planner": {
                "name": "Project Planner Agent",
                "description": "Strategic planning and optimization suggestions", 
                "schedule": "weekly",
                "enabled": True,
                "last_run": None,
                "triggers": ["milestone_reached", "performance_issues", "weekly_schedule"],
                "thresholds": {
                    "performance_degradation": 0.20,  # 20% performance drop
                    "technical_debt_score": 7  # High technical debt
                }
            },
            "worker": {
                "name": "Worker Agent",
                "description": "Automated maintenance and routine tasks",
                "schedule": "daily",
                "enabled": True, 
                "last_run": None,
                "triggers": ["maintenance_needed", "automated_fixes", "daily_schedule"],
                "thresholds": {
                    "pending_fixes": 3,  # 3+ automated fixes pending
                    "maintenance_overdue": 7  # 7 days since last maintenance
                }
            },
            "architect": {
                "name": "Architect Agent",
                "description": "Proactive design reviews and architecture optimization",
                "schedule": "weekly",
                "enabled": True,
                "last_run": None, 
                "triggers": ["design_issues", "scalability_concerns", "weekly_schedule"],
                "thresholds": {
                    "design_violations": 5,  # 5+ design pattern violations
                    "coupling_score": 8  # High coupling detected
                }
            },
            "prd_writer": {
                "name": "PRD Writer Agent", 
                "description": "Automated documentation updates and improvements",
                "schedule": "daily",
                "enabled": True,
                "last_run": None,
                "triggers": ["api_changes", "feature_updates", "daily_schedule"],
                "thresholds": {
                    "doc_outdated_days": 3,  # Documentation 3+ days old
                    "api_changes": 2  # 2+ API changes without docs
                }
            }
        }
        
        # Load existing status
        self._load_agent_status()
        
    def _setup_logging(self) -> logging.Logger:
        """Setup logging for proactive agents"""
        logger = logging.getLogger('ProactiveAgents')
        logger.setLevel(logging.INFO)
        
        # Create handler
        handler = logging.FileHandler(self.log_file)
        handler.setLevel(logging.INFO)
        
        # Create formatter
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)
        
        # Console handler
        console = logging.StreamHandler()
        console.setLevel(logging.INFO)
        console.setFormatter(formatter)
        logger.addHandler(console)
        
        return logger
    
    def _load_agent_status(self):
        """Load agent status from file"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    saved_status = json.load(f)
                    
                # Merge with defaults
                for agent_id, config in saved_status.items():
                    if agent_id in self.agents_config:
                        self.agents_config[agent_id].update(config)
                        
            except Exception as e:
                self.logger.error(f"Error loading agent status: {e}")
    
    def _save_agent_status(self):
        """Save agent status to file"""
        try:
            with open(self.config_file, 'w') as f:
                json.dump(self.agents_config, f, indent=2, default=str)
        except Exception as e:
            self.logger.error(f"Error saving agent status: {e}")
    
    def trigger_scanner_agent(self) -> bool:
        """Trigger Scanner Agent for proactive analysis"""
        self.logger.info("🔍 Triggering Scanner Agent for proactive analysis...")
        
        try:
            # Use Claude Code Task tool to trigger scanner agent
            result = self._execute_agent_task(
                agent_type="scanner",
                task_description="Proactive code analysis", 
                task_prompt=f"""
                Perform comprehensive proactive analysis of the Nespresso Triple AAA project:
                
                1. **Code Quality Analysis**: Scan all Python files for potential issues
                2. **Performance Bottlenecks**: Identify slow queries, inefficient algorithms
                3. **Security Vulnerabilities**: Check for security issues in database connections
                4. **Architecture Review**: Analyze current structure for improvements
                5. **Technical Debt**: Identify areas needing refactoring
                6. **Dependencies**: Check for outdated or vulnerable dependencies
                
                Focus on actionable recommendations that can be implemented by other agents.
                Prioritize findings by impact and effort required.
                
                Project location: {self.project_root}
                """
            )
            
            self.agents_config["scanner"]["last_run"] = datetime.now().isoformat()
            self._save_agent_status()
            
            self.logger.info("✅ Scanner Agent completed proactive analysis")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Scanner Agent failed: {e}")
            return False
    
    def trigger_refactor_agent(self) -> bool:
        """Trigger Refactor Agent for automatic code organization"""
        self.logger.info("🔄 Triggering Refactor Agent for code organization...")
        
        try:
            # Find large files that need refactoring
            large_files = self._find_large_files()
            
            if not large_files:
                self.logger.info("ℹ️ No large files found requiring refactoring")
                return True
            
            result = self._execute_agent_task(
                agent_type="refactor",
                task_description="Automatic code refactoring",
                task_prompt=f"""
                Proactively refactor and organize the following large files in the Nespresso project:
                
                Large files detected (>500 lines):
                {chr(10).join([f'- {f["file"]} ({f["lines"]} lines)' for f in large_files])}
                
                Tasks:
                1. **Split Large Files**: Break down files >500 lines into logical modules
                2. **Extract Common Functions**: Identify and extract reusable components
                3. **Improve Code Organization**: Reorganize imports and function groupings
                4. **Add Type Hints**: Improve code clarity with proper type annotations
                5. **Optimize Imports**: Remove unused imports, organize import groups
                
                Follow project's SLON, KISS, DRY principles.
                Maintain all existing functionality while improving maintainability.
                
                Project location: {self.project_root}
                """
            )
            
            self.agents_config["refactor"]["last_run"] = datetime.now().isoformat()
            self._save_agent_status()
            
            self.logger.info("✅ Refactor Agent completed code organization")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Refactor Agent failed: {e}")
            return False
    
    def trigger_auditor_agent(self) -> bool:
        """Trigger Auditor Agent for continuous quality verification"""
        self.logger.info("✅ Triggering Auditor Agent for quality verification...")
        
        try:
            result = self._execute_agent_task(
                agent_type="auditor",
                task_description="Quality verification audit",
                task_prompt=f"""
                Perform comprehensive quality audit of the Nespresso Triple AAA project:
                
                1. **Code Quality Assessment**: 
                   - Run static analysis on all Python files
                   - Check adherence to PEP 8 standards
                   - Verify proper error handling
                
                2. **Test Coverage Analysis**:
                   - Identify untested code paths
                   - Suggest critical test cases
                   - Verify existing tests pass
                
                3. **Database Integrity Checks**:
                   - Run validation scripts
                   - Check data consistency
                   - Verify backup procedures
                
                4. **Documentation Audit**:
                   - Ensure all functions have docstrings
                   - Check README accuracy
                   - Verify configuration documentation
                
                5. **Security Review**:
                   - Check for hardcoded credentials
                   - Verify secure database connections
                   - Review file permissions
                
                6. **Performance Verification**:
                   - Run daily health checks
                   - Verify system response times
                   - Check resource usage
                
                Provide actionable recommendations for any issues found.
                
                Project location: {self.project_root}
                """
            )
            
            self.agents_config["auditor"]["last_run"] = datetime.now().isoformat()
            self._save_agent_status()
            
            self.logger.info("✅ Auditor Agent completed quality verification")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Auditor Agent failed: {e}")
            return False
    
    def trigger_planner_agent(self) -> bool:
        """Trigger Project Planner Agent for strategic suggestions"""
        self.logger.info("📋 Triggering Project Planner Agent for strategic planning...")
        
        try:
            result = self._execute_agent_task(
                agent_type="project-planner",
                task_description="Strategic planning and optimization",
                task_prompt=f"""
                Create strategic optimization plan for the Nespresso Triple AAA project:
                
                1. **Performance Optimization Roadmap**:
                   - Analyze current database performance
                   - Plan query optimization strategies  
                   - Design scalability improvements
                
                2. **Technical Debt Management**:
                   - Identify high-priority technical debt
                   - Create refactoring timeline
                   - Prioritize maintenance tasks
                
                3. **Feature Enhancement Pipeline**:
                   - Suggest new automation opportunities
                   - Plan dashboard improvements
                   - Design better reporting capabilities
                
                4. **Infrastructure Improvements**:
                   - Review current PostgreSQL setup
                   - Plan monitoring enhancements
                   - Design backup and recovery improvements
                
                5. **Team Productivity Enhancements**:
                   - Identify workflow optimizations  
                   - Suggest development tool improvements
                   - Plan training and documentation needs
                
                6. **Risk Assessment and Mitigation**:
                   - Identify potential system risks
                   - Plan disaster recovery procedures
                   - Design security enhancements
                
                Create detailed implementation plans with timelines and priorities.
                
                Project location: {self.project_root}
                """
            )
            
            self.agents_config["planner"]["last_run"] = datetime.now().isoformat()
            self._save_agent_status()
            
            self.logger.info("✅ Project Planner Agent completed strategic planning")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Project Planner Agent failed: {e}")
            return False
    
    def trigger_worker_agent(self) -> bool:
        """Trigger Worker Agent for automated maintenance"""
        self.logger.info("⚙️ Triggering Worker Agent for automated maintenance...")
        
        try:
            result = self._execute_agent_task(
                agent_type="worker", 
                task_description="Automated maintenance tasks",
                task_prompt=f"""
                Perform automated maintenance tasks for the Nespresso Triple AAA project:
                
                1. **Database Maintenance**:
                   - Run VACUUM and ANALYZE on PostgreSQL tables
                   - Update table statistics
                   - Clean up temporary files
                   - Verify index integrity
                
                2. **Log Management**:
                   - Rotate old log files
                   - Archive historical data
                   - Clean up debug files
                   - Compress large logs
                
                3. **Dependency Updates**:
                   - Check for package updates
                   - Update requirements.txt if needed
                   - Test compatibility with new versions
                   - Update security patches
                
                4. **Code Quality Fixes**:
                   - Fix simple linting issues
                   - Update import statements
                   - Add missing type hints where obvious
                   - Fix formatting issues
                
                5. **Configuration Updates**:
                   - Verify .env file completeness
                   - Update configuration documentation
                   - Check default settings
                   - Validate connection parameters
                
                6. **Automated Testing**:
                   - Run existing test suites
                   - Generate test reports
                   - Update test data if needed
                   - Verify CI/CD pipeline
                
                Focus on safe, automated improvements that don't require manual intervention.
                
                Project location: {self.project_root}
                """
            )
            
            self.agents_config["worker"]["last_run"] = datetime.now().isoformat()
            self._save_agent_status()
            
            self.logger.info("✅ Worker Agent completed automated maintenance")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Worker Agent failed: {e}")
            return False
    
    def trigger_architect_agent(self) -> bool:
        """Trigger Architect Agent for design reviews"""
        self.logger.info("🏗️ Triggering Architect Agent for design review...")
        
        try:
            result = self._execute_agent_task(
                agent_type="architect",
                task_description="Architecture review and optimization",
                task_prompt=f"""
                Perform comprehensive architecture review of the Nespresso Triple AAA project:
                
                1. **System Architecture Analysis**:
                   - Review current database schema design
                   - Analyze ETL pipeline architecture
                   - Evaluate component relationships
                   - Assess scalability bottlenecks
                
                2. **Design Pattern Review**:
                   - Identify design pattern violations
                   - Suggest architectural improvements
                   - Review separation of concerns
                   - Analyze coupling and cohesion
                
                3. **Performance Architecture**:
                   - Design query optimization strategies
                   - Plan caching layer implementation
                   - Review index design patterns
                   - Suggest connection pooling improvements
                
                4. **Security Architecture**:
                   - Review authentication mechanisms
                   - Analyze data access patterns
                   - Suggest encryption improvements
                   - Design audit trail enhancements
                
                5. **Scalability Planning**:
                   - Design horizontal scaling strategies
                   - Plan microservices migration path
                   - Review API design patterns
                   - Suggest load balancing approaches
                
                6. **Technology Stack Evaluation**:
                   - Assess current tech choices
                   - Suggest modern alternatives
                   - Plan migration strategies
                   - Evaluate integration patterns
                
                Follow SLON, KISS, DRY principles. Provide concrete, implementable recommendations.
                
                Project location: {self.project_root}
                """
            )
            
            self.agents_config["architect"]["last_run"] = datetime.now().isoformat()
            self._save_agent_status()
            
            self.logger.info("✅ Architect Agent completed design review")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ Architect Agent failed: {e}")
            return False
    
    def trigger_prd_writer_agent(self) -> bool:
        """Trigger PRD Writer Agent for documentation updates"""
        self.logger.info("📝 Triggering PRD Writer Agent for documentation...")
        
        try:
            result = self._execute_agent_task(
                agent_type="prd-writer",
                task_description="Documentation updates and improvements", 
                task_prompt=f"""
                Update and improve documentation for the Nespresso Triple AAA project:
                
                1. **API Documentation**:
                   - Document all database schemas
                   - Create API reference guides
                   - Update function documentation
                   - Add usage examples
                
                2. **User Documentation**:
                   - Update installation guides
                   - Create troubleshooting guides
                   - Write operational procedures
                   - Document configuration options
                
                3. **Developer Documentation**:
                   - Update architecture diagrams
                   - Document coding standards
                   - Create contribution guidelines
                   - Update development setup guides
                
                4. **Process Documentation**:
                   - Document ETL processes
                   - Create data validation procedures
                   - Write backup and recovery guides
                   - Document monitoring procedures
                
                5. **Training Materials**:
                   - Create quick start guides
                   - Write best practices documentation
                   - Create video script outlines
                   - Document common use cases
                
                6. **Release Documentation**:
                   - Update changelog
                   - Create release notes templates
                   - Document version upgrade procedures
                   - Write deployment checklists
                
                Focus on clear, actionable documentation that helps users and developers.
                
                Project location: {self.project_root}
                """
            )
            
            self.agents_config["prd_writer"]["last_run"] = datetime.now().isoformat()
            self._save_agent_status()
            
            self.logger.info("✅ PRD Writer Agent completed documentation updates")
            return True
            
        except Exception as e:
            self.logger.error(f"❌ PRD Writer Agent failed: {e}")
            return False
    
    def _execute_agent_task(self, agent_type: str, task_description: str, task_prompt: str) -> bool:
        """Execute agent task using Claude Code Task tool"""
        try:
            # This would be replaced with actual Claude Code Task tool integration
            # For now, we'll simulate the execution
            self.logger.info(f"Executing {agent_type} agent task: {task_description}")
            
            # Here we would use the actual Task tool:
            # result = task_tool.execute(subagent_type=agent_type, description=task_description, prompt=task_prompt)
            
            # For demonstration, we'll create a placeholder result
            timestamp = datetime.now().isoformat()
            result_file = self.project_root / 'logs' / f'{agent_type}_result_{timestamp[:10]}.md'
            
            with open(result_file, 'w') as f:
                f.write(f"# {agent_type.title()} Agent Result\n\n")
                f.write(f"**Timestamp**: {timestamp}\n")
                f.write(f"**Task**: {task_description}\n\n")
                f.write(f"**Prompt**: {task_prompt}\n\n")
                f.write("**Status**: Executed (placeholder - would contain actual agent results)\n")
            
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to execute {agent_type} agent: {e}")
            return False
    
    def _find_large_files(self) -> List[Dict[str, Any]]:
        """Find Python files larger than threshold"""
        large_files = []
        
        for py_file in self.project_root.rglob("*.py"):
            try:
                with open(py_file, 'r', encoding='utf-8') as f:
                    line_count = sum(1 for _ in f)
                    
                if line_count > self.agents_config["refactor"]["thresholds"]["file_size_lines"]:
                    large_files.append({
                        "file": str(py_file.relative_to(self.project_root)),
                        "lines": line_count
                    })
            except Exception as e:
                self.logger.debug(f"Could not analyze {py_file}: {e}")
        
        return large_files
    
    def setup_schedules(self):
        """Setup all agent schedules"""
        self.logger.info("⏰ Setting up proactive agent schedules...")
        
        # Schedule agents based on their configuration
        for agent_id, config in self.agents_config.items():
            if not config["enabled"]:
                continue
                
            schedule_type = config["schedule"]
            agent_method = getattr(self, f"trigger_{agent_id}_agent", None)
            
            if not agent_method:
                self.logger.error(f"No trigger method found for {agent_id}")
                continue
            
            if schedule_type == "hourly":
                schedule.every().hour.do(agent_method)
                self.logger.info(f"📅 {config['name']} scheduled hourly")
                
            elif schedule_type == "daily": 
                schedule.every().day.at("02:00").do(agent_method)
                self.logger.info(f"📅 {config['name']} scheduled daily at 2:00 AM")
                
            elif schedule_type == "weekly":
                schedule.every().sunday.at("01:00").do(agent_method)
                self.logger.info(f"📅 {config['name']} scheduled weekly on Sunday at 1:00 AM")
    
    def run_scheduler(self):
        """Run the agent scheduler continuously"""
        self.logger.info("🚀 Starting proactive agent scheduler...")
        
        try:
            while True:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
                
        except KeyboardInterrupt:
            self.logger.info("⏹️ Agent scheduler stopped by user")
        except Exception as e:
            self.logger.error(f"❌ Scheduler error: {e}")
    
    def trigger_all_agents_once(self):
        """Trigger all agents once for immediate execution"""
        self.logger.info("🔄 Running all proactive agents immediately...")
        
        results = {}
        
        # Run agents in optimal order
        agent_order = ["scanner", "auditor", "refactor", "architect", "planner", "worker", "prd_writer"]
        
        for agent_id in agent_order:
            if self.agents_config[agent_id]["enabled"]:
                agent_method = getattr(self, f"trigger_{agent_id}_agent", None)
                if agent_method:
                    self.logger.info(f"Running {self.agents_config[agent_id]['name']}...")
                    results[agent_id] = agent_method()
                else:
                    self.logger.error(f"No trigger method for {agent_id}")
                    results[agent_id] = False
            else:
                self.logger.info(f"Skipping disabled agent: {agent_id}")
                results[agent_id] = None
        
        # Summary
        successful = sum(1 for r in results.values() if r is True)
        failed = sum(1 for r in results.values() if r is False)
        skipped = sum(1 for r in results.values() if r is None)
        
        self.logger.info(f"🎯 Agent execution summary: {successful} successful, {failed} failed, {skipped} skipped")
        
        return results
    
    def get_agent_status(self) -> Dict[str, Any]:
        """Get current status of all agents"""
        status = {
            "timestamp": datetime.now().isoformat(),
            "project_root": str(self.project_root),
            "agents": {}
        }
        
        for agent_id, config in self.agents_config.items():
            status["agents"][agent_id] = {
                "name": config["name"],
                "enabled": config["enabled"],
                "schedule": config["schedule"], 
                "last_run": config["last_run"],
                "status": "active" if config["enabled"] else "disabled"
            }
        
        return status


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