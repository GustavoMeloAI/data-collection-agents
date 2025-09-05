#!/usr/bin/env python3
"""
Agent Scheduler

This module handles scheduling and running agents at specified intervals.
"""

import schedule
import time
import logging
from typing import Dict, Any


class AgentScheduler:
    """Manages agent scheduling and execution"""
    
    def __init__(self, agents_config: Dict[str, Any], triggers):
        self.agents_config = agents_config
        self.triggers = triggers
        self.logger = logging.getLogger('AgentScheduler')
    
    def setup_schedules(self):
        """Setup all agent schedules"""
        self.logger.info("⏰ Setting up proactive agent schedules...")
        
        # Schedule agents based on their configuration
        for agent_id, config in self.agents_config.items():
            if not config["enabled"]:
                continue
                
            schedule_type = config["schedule"]
            agent_method = getattr(self.triggers, f"trigger_{agent_id}_agent", None)
            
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
                
            elif schedule_type == "on_demand":
                # Agent Organizer runs on-demand only
                self.logger.info(f"📅 {config['name']} configured for on-demand execution only")
    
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
        
        # Run agents in optimal order (Agent Organizer first for strategic coordination)
        agent_order = ["agent_organizer", "product_manager", "ai_engineer", "data_engineer", "data_scientist", "database_optimizer", "postgresql_pglite_pro", "graphql_architect", "ml_engineer", "prompt_engineer", "backend_architect", "scanner", "auditor", "refactor", "architect", "planner", "worker", "prd_writer", "documentation_expert", "security_auditor"]
        
        for agent_id in agent_order:
            if agent_id in self.agents_config and self.agents_config[agent_id]["enabled"]:
                agent_method = getattr(self.triggers, f"trigger_{agent_id}", None)
                if not agent_method:
                    # Handle different naming patterns
                    agent_method = getattr(self.triggers, f"trigger_{agent_id}_agent", None)
                    
                if agent_method:
                    self.logger.info(f"Running {self.agents_config[agent_id]['name']}...")
                    results[agent_id] = agent_method()
                else:
                    self.logger.error(f"No trigger method for {agent_id}")
                    results[agent_id] = False
            else:
                if agent_id in self.agents_config:
                    self.logger.info(f"Skipping disabled agent: {agent_id}")
                    results[agent_id] = None
                else:
                    self.logger.debug(f"Agent {agent_id} not found in config")
                    results[agent_id] = None
        
        # Summary
        successful = sum(1 for r in results.values() if r is True)
        failed = sum(1 for r in results.values() if r is False)
        skipped = sum(1 for r in results.values() if r is None)
        
        self.logger.info(f"🎯 Agent execution summary: {successful} successful, {failed} failed, {skipped} skipped")
        
        return results