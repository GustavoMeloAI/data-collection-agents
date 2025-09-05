"""
Proactive Agents Configuration System

This module provides automated agent management for the Nespresso Triple AAA project,
including agent scheduling, execution, and monitoring capabilities.
"""

from .manager import ProactiveAgentManager
from .config import AgentConfig
from .scheduler import AgentScheduler
from .triggers import AgentTriggers

__version__ = "1.0.0"
__all__ = [
    "ProactiveAgentManager",
    "AgentConfig", 
    "AgentScheduler",
    "AgentTriggers"
]