# Nespresso Triple AAA - Proactive Agents

This directory contains all 20 proactive agents organized by functional categories. Each agent operates autonomously to maintain, optimize, and improve the project continuously.

## Agent Categories

### 🏗️ [Development](development/)
**5 agents** focused on software development, architecture, and code management
- Architect Agent - Design reviews and architecture optimization
- Worker Agent - Automated maintenance and routine tasks
- Refactor Agent - Code organization and cleanup
- Backend Architect - Scalable backend system design
- GraphQL Architect - High-performance GraphQL APIs

### 📊 [Data](data/)
**4 agents** specialized in data engineering, analytics, and database management
- Data Engineer - Scalable data infrastructure and ETL/ELT pipelines
- Data Scientist - Advanced SQL analytics and BigQuery optimization
- Database Optimizer - Query optimization and performance tuning
- PostgreSQL PgLite Pro - PostgreSQL and in-browser database solutions

### 🤖 [AI & Machine Learning](ai-ml/)
**4 agents** for artificial intelligence and machine learning systems
- AI Engineer - LLM-powered applications and RAG systems
- ML Engineer - Production ML systems and MLOps
- Prompt Engineer - Advanced LLM interaction design
- Agent Organizer - Multi-agent task coordination

### 💼 [Business](business/)
**2 agents** focused on product management and business alignment
- Product Manager - Strategic product vision and roadmaps
- Documentation Expert - Comprehensive technical documentation

### 🔒 [Quality & Security](quality-security/)
**2 agents** ensuring quality assurance and security
- Auditor Agent - Continuous quality verification
- Security Auditor - Comprehensive security assessments

### ⚙️ [Operations](operations/)
**3 agents** managing project operations and documentation
- Scanner Agent - Proactive code analysis and reconnaissance
- Project Planner Agent - Strategic planning and optimization
- PRD Writer Agent - Automated documentation updates

## Agent Structure

Each agent is organized in its own folder with:
```
category/agent-name/
├── config.yaml       # Agent configuration and settings
├── README.md         # Agent documentation
├── prompts/          # Agent-specific prompts (if applicable)  
└── __init__.py       # Python module initialization
```

## Infrastructure

The [infrastructure](infrastructure/) folder contains:
- `config.py` - Central agent configuration definitions
- `manager.py` - Proactive agent management system
- `scheduler.py` - Agent scheduling and execution
- `triggers.py` - Agent trigger conditions

## Usage

Agents are automatically triggered based on:
- **File changes**: Code modifications, additions, deletions
- **Time schedules**: Daily, weekly, hourly operations
- **Thresholds**: Complexity, performance, quality metrics
- **Events**: Commits, deployments, milestones

## Agent Coordination

The system supports both individual agent execution and coordinated multi-agent workflows:

1. **Individual**: Each agent operates independently based on its triggers
2. **Coordinated**: Agent Organizer orchestrates complex multi-agent tasks
3. **Sequential**: Optimal execution order ensures dependencies are respected

## Getting Started

1. **Configuration**: Review individual agent `config.yaml` files
2. **Triggers**: Understand what activates each agent
3. **Scheduling**: Set up automated execution schedules
4. **Monitoring**: Track agent performance and results

For detailed information about each agent, visit its respective folder and README.md file.