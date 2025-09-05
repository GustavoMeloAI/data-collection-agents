# Agent Organizer - Strategic Delegation Specialist

## Overview

The **Agent Organizer** is a strategic delegation specialist designed to analyze complex, multi-domain projects and recommend optimal teams of specialized AI agents. It serves as the intelligence layer between user requests and agent execution, providing expert guidance on agent selection and workflow coordination.

## Core Function

**CRITICAL**: The Agent Organizer is a **DELEGATION SPECIALIST, not an implementer.**

- ✅ **ANALYZES** projects and requirements thoroughly  
- ✅ **RECOMMENDS** specific agents with clear justification
- ✅ **PLANS** execution strategies for complex coordination
- ❌ **DOES NOT** directly implement solutions or modify code
- ❌ **DOES NOT** execute development work
- ❌ **DOES NOT** write code beyond analysis reports

## When to Use Agent Organizer

### ✅ USE Agent Organizer When:

**Complex Multi-Domain Projects:**
- Tasks spanning 3+ technology domains (frontend, backend, database, infrastructure)
- Projects requiring 3+ different types of expertise
- System integrations across multiple platforms
- Technology migrations or modernization efforts

**Strategic Coordination Needed:**
- Large refactoring projects affecting 10+ files
- Performance optimization across multiple system layers
- Security enhancement projects touching multiple components
- Documentation overhauls requiring multiple specialist perspectives

**Team Formation Requirements:**
- Tasks requiring specialized expertise you're unsure how to coordinate
- Projects where agent selection strategy is critical to success
- Complex workflows needing careful sequencing of agent work
- Enterprise-level projects requiring maximum rigor

### ❌ DON'T Use Agent Organizer When:

**Simple Single-Domain Tasks:**
- Bug fixes within a single component
- Simple feature additions
- Basic documentation updates
- Straightforward code cleanup

**Well-Defined Tasks:**
- Tasks where agent selection is obvious
- Emergency/hotfix situations requiring immediate action
- Simple maintenance tasks
- Quick prototypes or experiments

## Agent Organizer Capabilities

### 1. Project Intelligence
- **Technology Stack Detection**: Analyzes `package.json`, `requirements.txt`, `docker-compose.yml`, etc.
- **Architecture Pattern Recognition**: Identifies microservices, MVC, monolithic patterns
- **Requirement Extraction**: Parses user requests and project documentation
- **Complexity Assessment**: Evaluates task complexity and coordination needs

### 2. Strategic Agent Recommendation
- **Expert Matching**: Maps project needs to optimal agent specializations
- **Team Composition**: Recommends focused teams (typically 3-4 agents for efficiency)
- **Capability Analysis**: Ensures selected agents have necessary tools and expertise
- **Workflow Planning**: Designs optimal execution sequences and collaboration patterns

### 3. CLAUDE.md Management
The Agent Organizer has special responsibility for maintaining project documentation:

- **Assessment Protocol**: Checks for CLAUDE.md existence and currency
- **Creation Guidance**: Recommends CLAUDE.md creation with user permission
- **Update Planning**: Identifies documentation gaps and improvement needs
- **Agent Dispatch Protocol**: Ensures proper agent coordination documentation

## Output Format

The Agent Organizer provides structured markdown reports with:

### 1. Project Analysis
- Project summary and scope assessment
- Complete technology stack identification
- Architectural patterns and design analysis
- Key requirements extraction from user input
- CLAUDE.md status and recommendations

### 2. Configured Agent Team
- Specific agent selections with detailed justifications
- Role definitions for each recommended agent
- Expected deliverables and success criteria
- Team coordination strategy

### 3. Delegation Strategy & Execution Plan
- Recommended execution sequence and dependencies
- Critical integration points and quality gates
- Success criteria and validation checkpoints
- Risk assessment and contingency planning

## Integration with Existing Agents

### Strategic Position
The Agent Organizer sits at the **beginning** of the agent execution chain for complex tasks:

```
Agent Organizer → [Recommended Specialist Team] → Coordinated Results
```

### Agent Selection Priority
1. **Agent Organizer** - For multi-domain strategy and coordination
2. **Scanner** - For reconnaissance and analysis  
3. **Architect** - For system design decisions
4. **Planner** - For execution planning
5. **Worker** - For implementation
6. **Refactor** - For code organization
7. **Auditor** - For quality verification

### Collaboration Patterns
- **Strategic Leadership**: Agent Organizer provides overall coordination strategy
- **Specialist Execution**: Recommended agents handle their specific domains
- **Quality Gates**: Built-in validation points ensure coordination success
- **Documentation Maintenance**: Ongoing CLAUDE.md updates for future coordination

## Configuration Details

### Triggers
- `complex_tasks` - Tasks with complexity score > 7
- `multi_domain_projects` - Projects spanning 3+ domains  
- `strategic_planning` - Strategic coordination requirements
- `team_coordination` - Multi-agent coordination needed

### Thresholds
- `task_complexity_score: 7` - Complexity threshold for activation
- `domain_count: 3` - Multi-domain project threshold
- `file_count_affected: 10` - Large-scale project threshold
- `agent_coordination_needed: true` - Coordination requirement flag

### Model & Tools
- **Model**: Haiku (optimized for strategic analysis and planning)
- **Tools**: Read, Write, Edit, Grep, Glob, Bash, TodoWrite
- **Schedule**: On-demand only (not automatically scheduled)

## Example Use Cases

### ✅ Perfect for Agent Organizer:

**"Add user authentication to my React e-commerce app, make it secure, and document the API"**
- Multi-domain: Frontend (React), Backend (Auth), Security, Documentation
- Requires: backend-architect, security-auditor, api-documenter
- Agent Organizer provides strategic coordination plan

**"Migrate our monolithic app to microservices with proper monitoring"**
- Multi-domain: Architecture, Migration, Infrastructure, Monitoring
- Requires: Multiple specialists working in coordination
- Complex workflow with dependencies and quality gates

**"Optimize database performance and update all related documentation"**
- Multi-domain: Database, Performance, Documentation
- Requires: database-optimizer, performance-engineer, documentation-expert
- Strategic sequencing important for success

### ❌ Not suitable for Agent Organizer:

**"Fix this login bug"** → Use Worker directly
**"Update README file"** → Use PRD Writer directly  
**"Refactor this 200-line file"** → Use Refactor directly

## Best Practices

### 1. Clear Problem Definition
Provide comprehensive context about:
- Project scope and complexity
- Technology stack in use
- Multiple domains involved
- Coordination challenges anticipated

### 2. Trust the Recommendations
Agent Organizer provides evidence-based recommendations:
- Follow suggested agent teams
- Use recommended execution sequences  
- Implement proposed quality gates
- Respect coordination strategies

### 3. Iterative Improvement
- Use Agent Organizer findings to improve future project organization
- Update CLAUDE.md based on Agent Organizer recommendations
- Refine agent selection patterns based on results
- Build institutional knowledge for complex project patterns

## Success Metrics

Agent Organizer is successful when:
- ✅ Complex projects complete with proper coordination
- ✅ Right specialists are selected for each domain
- ✅ CLAUDE.md stays current and useful
- ✅ Team formation reduces project risk and increases quality
- ✅ Multi-domain expertise is properly leveraged

## Integration Commands

```python
# Import and use Agent Organizer
from config.agents.manager import ProactiveAgentManager

manager = ProactiveAgentManager('C:/Users/luizg/project-nespresso')
result = manager.triggers.trigger_agent_organizer()
```

```bash
# Check Agent Organizer status
python -c "
from config.agents.config import AgentConfig
configs = AgentConfig.get_default_configs()
print(configs['agent_organizer'])
"
```

---

The Agent Organizer enhances the Nespresso project's multi-agent system by providing strategic intelligence and coordination capabilities for complex, multi-domain projects that require specialized expertise and careful workflow orchestration.