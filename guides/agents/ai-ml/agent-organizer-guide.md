# Agent Organizer Guide

## Overview

The Agent Organizer serves as the central coordination system for managing and organizing all agents within the Nespresso Triple AAA Regenerative Program project. This guide provides the organizational structure, selection guidelines, and coordination patterns for effective multi-agent collaboration.

## Core Philosophy

The Agent Organizer follows SLON principles (Simple, Lean, One thing, No overengineering) and emphasizes automatic agent selection based on task context, specialized tool optimization for each role, and seamless multi-agent coordination for complex workflows.

## Agent Organization Structure

### `/development/` - Core Development Agents
**Purpose**: Software engineering and architecture tasks

- **architect**: Systems architecture and design decisions
- **worker**: Feature implementation and bug fixes  
- **refactor**: Code refactoring and modularization (auto-triggered for 500+ line files)
- **backend-architect**: Backend system design and optimization
- **graphql-architect**: GraphQL API design and implementation

### `/data/` - Data Engineering & Analytics
**Purpose**: Data processing, analysis, and database optimization

- **data-engineer**: Scalable data infrastructure and ETL/ELT pipelines
- **data-scientist**: Advanced analytics and business intelligence
- **database-optimizer**: Database performance optimization
- **postgresql-pglite-pro**: PostgreSQL and PgLite specialized optimization

### `/ai-ml/` - AI & Machine Learning
**Purpose**: AI system development and machine learning operations

- **ai-engineer**: LLM applications, RAG systems, and AI integration
- **ml-engineer**: Production ML systems and MLOps automation
- **prompt-engineer**: Advanced prompting techniques and agentic workflows
- **agent-organizer**: Multi-agent coordination and workflow management

### `/business/` - Business & Product Management  
**Purpose**: Business requirements and product strategy

- **product-manager**: Product requirements documentation (PRD)
- **documentation-expert**: Comprehensive documentation creation and management

### `/quality-security/` - Quality Assurance & Security
**Purpose**: Code quality, testing, and security auditing

- **auditor**: Task completion verification and quality assurance
- **security-auditor**: Security assessment and vulnerability analysis

### `/operations/` - Operations & Project Management
**Purpose**: Project planning, scanning, and operational management

- **scanner**: Comprehensive codebase analysis and reconnaissance
- **project-planner**: Strategic project planning and task breakdown
- **prd-writer**: Product Requirements Document creation and management

### `/infrastructure/` - System Infrastructure
**Purpose**: Technical infrastructure for agent management

- **config.py**: Agent configuration management
- **manager.py**: Agent lifecycle management  
- **scheduler.py**: Agent task scheduling
- **triggers.py**: Agent trigger mechanisms

## Agent Selection Guidelines

### Automatic Detection Patterns

The system automatically selects appropriate agents based on task characteristics:

**Analysis & Research Tasks** → **Scanner Agent** (`/operations/scanner`)
- Codebase analysis and understanding
- System reconnaissance and mapping
- Technology stack assessment
- Legacy system analysis

**Strategic Planning Tasks** → **Project Planner Agent** (`/operations/project-planner`)
- Project roadmap development  
- Task breakdown and estimation
- Resource planning and allocation
- Risk assessment and mitigation

**Implementation Tasks** → **Worker Agent** (`/development/worker`)
- Feature development and bug fixes
- Code implementation and testing
- Configuration setup and deployment
- Script development and automation

**Architecture & Design Tasks** → **Architect Agent** (`/development/architect`)
- System architecture design
- Technology stack selection
- Design pattern implementation
- Performance optimization strategy

**Documentation Tasks** → **Documentation Expert** (`/business/documentation-expert`)
- Technical documentation creation
- User guide development
- API documentation
- Process documentation

**Code Organization Tasks** → **Refactor Specialist** (`/development/refactor`)
- Large file refactoring (500+ lines - auto-triggered)
- Component extraction and modularization
- Code organization improvements
- Dependency cleanup

**Quality Verification Tasks** → **Auditor Agent** (`/quality-security/auditor`)
- Code review and quality assessment
- Task completion verification  
- Standards compliance checking
- Performance validation

### Multi-Agent Coordination Workflow

**Phase 1: Information Gathering**
- **Scanner Agent** performs comprehensive analysis
- Identifies system components, dependencies, and constraints
- Creates baseline understanding of current state

**Phase 2: Strategic Planning** 
- **Project Planner Agent** develops implementation strategy
- Breaks down complex tasks into manageable components
- Identifies resource requirements and timeline

**Phase 3: Implementation**
- **Worker Agent** + **Architect Agent** collaborate on development
- Worker handles implementation while Architect provides design guidance
- Specialized agents (Backend, GraphQL, etc.) contribute domain expertise

**Phase 4: Code Organization**
- **Refactor Specialist** proactively optimizes large files (500+ lines)
- Improves code structure and maintainability
- Creates logical component boundaries

**Phase 5: Quality Assurance**
- **Auditor Agent** validates implementation quality
- **Security Auditor** ensures security compliance
- Provides feedback for continuous improvement

## Specialized Agent Use Cases

### Data & Analytics Workflow
```
Complex Data Analysis → Data Scientist Agent
↓
Data Pipeline Development → Data Engineer Agent  
↓
Database Optimization → Database Optimizer Agent
↓
PostgreSQL Specific Tasks → PostgreSQL PgLite Pro Agent
```

### AI & ML Development Workflow
```
AI System Architecture → AI Engineer Agent
↓
Advanced Prompting & Reasoning → Prompt Engineer Agent
↓
Production ML Deployment → ML Engineer Agent
↓
Multi-Agent Coordination → Agent Organizer
```

### Business & Documentation Workflow
```
Product Strategy → Product Manager Agent
↓
Requirements Documentation → PRD Writer Agent
↓ 
Technical Documentation → Documentation Expert Agent
```

## Agent Collaboration Patterns

### Collaborative Development Pattern
- **Architect** provides high-level design
- **Worker** implements detailed functionality
- **Refactor** optimizes code structure
- **Auditor** validates quality and completion

### Data-Driven Decision Pattern
- **Scanner** analyzes current state
- **Data Scientist** provides analytical insights
- **Project Planner** creates data-informed strategy
- **Implementation teams** execute based on data

### Security-First Development Pattern
- **Security Auditor** establishes security requirements
- **Architect** designs security-compliant architecture
- **Worker** implements with security best practices
- **Auditor** validates security compliance

## Configuration Management

### Agent Configuration Reference
All agents are configured through their respective `config.yaml` files located at:
```
C:\Users\luizg\temp-project-test\config\agents\[category]\[agent-name]\config.yaml
```

### Common Configuration Elements
- **Automatic Triggers**: Conditions that activate agents automatically
- **Tool Access**: Specific tools available to each agent
- **Collaboration Rules**: How agents interact with each other
- **Performance Thresholds**: Metrics that trigger agent involvement

## Best Practices for Agent Coordination

### Task Assignment
1. **Clear Scope Definition**: Define specific, actionable tasks for each agent
2. **Dependency Management**: Identify and manage inter-agent dependencies
3. **Progress Tracking**: Monitor agent progress and coordinate handoffs
4. **Quality Gates**: Implement validation points between agent activities

### Communication Protocols
1. **Structured Handoffs**: Clear information transfer between agents
2. **Status Updates**: Regular progress communication across agents
3. **Conflict Resolution**: Procedures for resolving conflicting recommendations
4. **Documentation Standards**: Consistent documentation across all agents

### Performance Optimization
1. **Parallel Execution**: Identify tasks that can run simultaneously
2. **Resource Management**: Optimize resource allocation across agents
3. **Caching Strategies**: Avoid redundant work through effective caching
4. **Continuous Improvement**: Learn from agent interactions to improve coordination

## Success Metrics

### Individual Agent Performance
- Task completion rate and quality
- Response time and efficiency
- User satisfaction with outputs
- Integration effectiveness with other agents

### Multi-Agent Coordination Effectiveness  
- Workflow completion time
- Handoff efficiency between agents
- Conflict resolution effectiveness
- Overall project delivery success

### System-Level Metrics
- Project delivery timeline adherence
- Quality of final deliverables  
- Resource utilization efficiency
- Stakeholder satisfaction

## Future Evolution

### Emerging Capabilities
- **Self-Improving Agents**: Agents that learn and improve from experience
- **Dynamic Specialization**: Agents that adapt their capabilities based on needs
- **Predictive Coordination**: Proactive agent coordination based on predictive analytics
- **Cross-Project Learning**: Agents that share knowledge across different projects

### Expansion Areas
- **Domain-Specific Agents**: Specialized agents for specific business domains
- **Integration Agents**: Specialized agents for third-party system integration
- **Compliance Agents**: Specialized agents for regulatory and compliance requirements
- **Innovation Agents**: Focused on exploring new technologies and approaches

The Agent Organizer system provides a robust framework for coordinating sophisticated multi-agent workflows while maintaining simplicity, efficiency, and high-quality outcomes across all project activities.

---
*Organization Structure Based On: [claude-code-sub-agents](https://github.com/lst97/claude-code-sub-agents)*  
*Created By: Luiz Gustavo - Wolthers*  
*Project: Nespresso Triple AAA Regenerative Program*