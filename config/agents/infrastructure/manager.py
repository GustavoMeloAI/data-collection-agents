#!/usr/bin/env python3
"""
Proactive Agent Manager

This module provides the main management interface for all proactive agents.
"""

import os
import sys
import json
import logging
from datetime import datetime
from typing import Dict, Any
from pathlib import Path

from .config import AgentConfig
from .triggers import AgentTriggers
from .scheduler import AgentScheduler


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
        self.agents_config = AgentConfig.get_default_configs()
        
        # Load existing status
        self._load_agent_status()
        
        # Initialize triggers and scheduler
        self.triggers = AgentTriggers(self.project_root, self.agents_config)
        self.scheduler = AgentScheduler(self.agents_config, self.triggers)
        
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
    
    def setup_schedules(self):
        """Setup all agent schedules"""
        self.scheduler.setup_schedules()
    
    def run_scheduler(self):
        """Run the agent scheduler continuously"""
        self.scheduler.run_scheduler()
    
    def trigger_all_agents_once(self):
        """Trigger all agents once for immediate execution"""
        results = self.scheduler.trigger_all_agents_once()
        self._save_agent_status()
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