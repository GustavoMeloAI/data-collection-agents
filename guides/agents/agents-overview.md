# Nespresso Triple AAA - Proactive Agents Guide

This guide provides comprehensive documentation for all 20 proactive agents in the Nespresso Triple AAA project. Each agent operates autonomously to maintain, optimize, and improve the project continuously.

## Agent Categories

### 🏗️ [Development Agents](development/)
**5 agents** focused on software development, architecture, and code management
- [Architect Agent](development/architect-guide.md) - Design reviews and architecture optimization
- [Worker Agent](development/worker-guide.md) - Automated maintenance and routine tasks
- [Refactor Agent](development/refactor-guide.md) - Code organization and cleanup
- [Backend Architect](development/backend-architect-guide.md) - Scalable backend system design
- [GraphQL Architect](development/graphql-architect-guide.md) - High-performance GraphQL APIs

### 📊 [Data Agents](data/)
**4 agents** specialized in data engineering, analytics, and database management
- [Data Engineer](data/data-engineer-guide.md) - Scalable data infrastructure and ETL/ELT pipelines
- [Data Scientist](data/data-scientist-guide.md) - Advanced SQL analytics and BigQuery optimization
- [Database Optimizer](data/database-optimizer-guide.md) - Query optimization and performance tuning
- [PostgreSQL PgLite Pro](data/postgresql-pglite-pro-guide.md) - PostgreSQL and in-browser database solutions

### 🤖 [AI & Machine Learning Agents](ai-ml/)
**4 agents** for artificial intelligence and machine learning systems
- [AI Engineer](ai-ml/ai-engineer-guide.md) - LLM-powered applications and RAG systems
- [ML Engineer](ai-ml/ml-engineer-guide.md) - Production ML systems and MLOps
- [Prompt Engineer](ai-ml/prompt-engineer-guide.md) - Advanced LLM interaction design
- [Agent Organizer](ai-ml/agent-organizer-guide.md) - Multi-agent task coordination

### 💼 [Business Agents](business/)
**2 agents** focused on product management and business alignment
- [Product Manager](business/product-manager-guide.md) - Strategic product vision and roadmaps
- [Documentation Expert](business/documentation-expert-guide.md) - Comprehensive technical documentation

### 🔒 [Quality & Security Agents](quality-security/)
**2 agents** ensuring quality assurance and security
- [Auditor Agent](quality-security/auditor-guide.md) - Continuous quality verification
- [Security Auditor](quality-security/security-auditor-guide.md) - Comprehensive security assessments

### ⚙️ [Operations Agents](operations/)
**3 agents** managing project operations and documentation
- [Scanner Agent](operations/scanner-guide.md) - Proactive code analysis and reconnaissance
- [Project Planner Agent](operations/project-planner-guide.md) - Strategic planning and optimization
- [PRD Writer Agent](operations/prd-writer-guide.md) - Automated documentation updates

## How to Use This Guide

Each agent guide includes:
- **Overview**: What the agent does and why it's important
- **Key Capabilities**: Main functions and features
- **Specialties**: Detailed expertise areas
- **Usage Patterns**: When and how the agent is triggered
- **Configuration**: Key settings and thresholds
- **Examples**: Real-world usage scenarios

## Agent Coordination

The system supports both individual agent execution and coordinated multi-agent workflows:

1. **Individual**: Each agent operates independently based on its triggers
2. **Coordinated**: Agent Organizer orchestrates complex multi-agent tasks  
3. **Sequential**: Optimal execution order ensures dependencies are respected

## Getting Started

1. **Browse by Category**: Start with the category that matches your needs
2. **Read Individual Guides**: Get detailed information about specific agents
3. **Check Configuration**: Review agent settings in the config folders
4. **Monitor Performance**: Track agent results and adjust thresholds

For technical configuration details, see the respective `config.yaml` files in the `/config/agents/` directory structure.