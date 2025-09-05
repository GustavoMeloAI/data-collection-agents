# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Nespresso Triple AAA regenerative program - tracks farm KPIs for sustainable coffee sourcing. Collaboration between Wolthers and Nespresso.

## Core Principles

1. **SLON** – Strive for Simplicity, Lean solutions, doing One clear thing, and No unnecessary overengineering
2. **Occam's Razor** – Every component must justify its existence with clear value
3. **KISS** – Prefer the simplest working design that solves the problem
4. **DRY** – Don't repeat logic; extract shared parts where it makes sense
5. **Root Cause Focus** – Fix fundamental problems, not symptoms

## Documentation Standards

- CLAUDE.md / PROJECT_STRUCTURE.md for project guidance
- Code review checklists, API and data-layer standards
- Architectural Decision Records (ADR) for design decisions

## Automatic Agent Selection

Claude Code automatically selects the appropriate agent based on task keywords and context. No need to specify agents manually.

### Automatic Detection Patterns
- **Analysis/Research tasks** → Scanner Agent (automatically triggered)
- **Planning tasks** → Project Planner Agent (automatically triggered)  
- **Implementation tasks** → Worker Agent (automatically triggered)
- **Architecture/Design tasks** → Architect Agent (automatically triggered)
- **Documentation tasks** → PRD Writer Agent (automatically triggered)
- **Code organization tasks** → Refactor Agent (automatically triggered)
- **Verification tasks** → Auditor Agent (automatically triggered)

### Example Auto-Detection
- "Analyze database performance" → Scanner Agent
- "Implement new feature" → Scanner → Planner → Worker
- "Code is messy" → Refactor Agent
- "Create documentation" → PRD Writer Agent
- "Design system architecture" → Architect Agent

## Working Method

One CLI command > Multiple tool calls

1. **Pattern Search**: `rg -n "pattern" --glob '!node_modules/*'` instead of multiple Grep calls
2. **File Finding**: `fd filename` or `fd .ext directory` instead of Glob tool
3. **File Preview**: `bat -n filepath` for syntax-highlighted preview with line numbers
4. **Bulk Refactoring**: `rg -l "pattern" | xargs sed -i 's/old/new/g'` for mass replacements
5. **Project Structure**: `tree -L 2 directories` for quick overview
6. **JSON Inspection**: `jq '.key' file.json` for quick JSON parsing

### Analysis Process

1. **Understand the Problem**
   - Analyze current system using all available tools
   - Identify SLON/KISS/DRY violations and bottlenecks
   - Document current architecture patterns

2. **Design Solution**
   - Apply SLON/KISS/DRY principles to create clean design
   - Focus on one clear responsibility per component
   - Minimize dependencies and coupling

3. **Create Implementation Plan**
   - Break down into logical phases
   - Identify risks and mitigation strategies
   - Define success criteria and rollback procedures

## Output Format

### **ARCHITECTURAL ANALYSIS**

**Current State**
- Key components and their responsibilities
- Major pain points or complexity issues
- Performance or maintainability concerns

**Proposed Solution**
- Clear architecture that follows SLON principles
- Component responsibilities and interfaces
- Why this approach solves the core problems

**Implementation Plan**
1. **Phase 1**: Foundation work - what needs to be done first
2. **Phase 2**: Core implementation - main changes
3. **Phase 3**: Integration and cleanup - final steps

**Risk Assessment**
- Major risks and how to mitigate them
- Rollback plan if things go wrong
- Success metrics to track progress

## Multi-Agent Coordination

### Best Practices for Multi-Agent Coordination

#### 1. **Information Gathering Phase**

- Deploy 3-4 scanner agents simultaneously for different aspects
- Assign specific domains: codebase, dependencies, documentation, external research
- Ensure no overlap in scanning responsibilities
- Aggregate findings before planning phase

#### 2. **Strategic Planning Phase**

- Use single Project Planner agent for consistency
- Feed all scanner results into comprehensive analysis
- Request maximum detail level and multi-phase breakdown
- Validate plan completeness before execution

#### 3. **Parallel Execution Phase**

- Deploy multiple worker agents for different plan phases
- Maintain clear separation of concerns between workers
- Implement synchronization points for dependent tasks
- Monitor progress across all parallel streams

#### 4. **Quality Assurance**

- Run Auditor agent after all workers complete
- Validate against original requirements from scanners
- Ensure no gaps in implementation coverage
- Confirm production readiness

#### 5. **Coordination Guidelines**

- **Always start with parallel scanning** for complex tasks
- **Single source of truth** for planning (one Project Planner)
- **Clear task boundaries** for parallel workers
- **Explicit synchronization** points between phases
- **Comprehensive validation** at completion

### When to Use ULTRATHINK

- **Complex, multi-faceted projects** requiring comprehensive analysis
- **Large codebases** with multiple interconnected components
- **Critical implementations** where thoroughness is paramount
- **Cross-domain tasks** involving code, documentation, and external research
- **High-stakes projects** requiring maximum quality assurance

## Usage Guidelines

### Best Practices

1. **Always start with Scanner** for complex or unfamiliar codebases
2. **Use Project Planner** for multi-step features and strategic planning
3. **Architect handles** design decisions and architectural evaluations
4. **PRD Writer** formalizes requirements before development
5. **Worker executes** with precision and quality focus
6. **Refactor PROACTIVELY** when files exceed 500 lines (automatic trigger)

**💡 Need help choosing?** Use the [Agent Selection Guide](agent-selection-guide.md) for detailed selection flowcharts and scenario-based selection matrices.

## Getting Started

1. **Identify your task type** using the [Agent Selection Guide](agent-selection-guide.md)
2. **Document requirements** (PRD Writer) for new features
3. **Implement precisely** (Worker) following the plan
4. **Optimize continuously** (Refactor) as code grows
5. **Verify completion** (Auditor) to ensure quality and requirement fulfillment before considering the task finished

## Available Agents

The project includes 20 specialized agents organized by function:

### Core Operations
- **Scanner Agent** - Proactive code analysis and reconnaissance (daily)
- **Auditor Agent** - Continuous quality verification (hourly)
- **Worker Agent** - Automated maintenance and routine tasks (daily)
- **Project Planner Agent** - Strategic planning and optimization (weekly)

### Development & Architecture
- **Architect Agent** - Design reviews and architecture optimization (weekly)
- **Refactor Agent** - Automatic code organization and cleanup (weekly)
- **Backend Architect** - Consultative backend systems architect (on_demand)
- **GraphQL Architect** - World-class GraphQL architect (on_demand)

### Data & Analytics
- **Data Engineer** - Scalable data infrastructure design (on_demand)
- **Data Scientist** - Advanced SQL and BigQuery optimization (on_demand)
- **Database Optimizer** - Database performance architect (on_demand)
- **PostgreSQL PgLite Pro** - PostgreSQL and PgLite expert (on_demand)

### AI & Machine Learning
- **AI Engineer** - LLM-powered applications and RAG systems (on_demand)
- **ML Engineer** - Production ML systems and MLOps (on_demand)
- **Prompt Engineer** - Advanced LLM interaction design (on_demand)
- **Agent Organizer** - Multi-agent task coordination (on_demand)

### Business & Documentation
- **Product Manager** - Strategic product management (on_demand)
- **Documentation Expert** - Technical documentation expert (on_demand)
- **PRD Writer Agent** - Automated documentation updates (daily)

### Security & Quality
- **Security Auditor** - Comprehensive security assessments (weekly)

## Agent Tools and Capabilities

Each agent comes with specialized tools optimized for their role:

- **Scanner**: 35 tools including Figma API integration, Context7 library access, full Playwright browser automation (25 tools), IDE integration, plus comprehensive file analysis and search capabilities
- **Project Planner**: 32 tools including IDE integration, Context7 library access, full Playwright browser automation, comprehensive research and documentation tools
- **Architect**: 7 tools focused on quick analysis (Bash, Grep, LS, WebSearch, TodoWrite, NotebookRead, Glob) for architectural assessment and documentation
- **PRD Writer**: 8 tools for research and documentation (Task, Bash, Grep, LS, Read, Write, WebSearch, Glob)
- **Worker**: 9 implementation-focused tools (Read, Write, Edit, MultiEdit, Bash, Grep, Glob, LS, TodoWrite) for precise code execution
- **Refactor**: 4 specialized tools (Read, Edit, Bash, Grep) for code analysis and restructuring
- **Auditor**: Comprehensive quality verification tools (Read, Grep, Glob) plus extensive analysis capabilities for thorough task completion validation