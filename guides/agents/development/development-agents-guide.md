# Development Agents Guide

This guide covers all development-focused agents that handle software architecture, code quality, and development workflows.

## Available Development Agents

### [Architect Agent](architect-guide.md)
- **Purpose**: Proactive design reviews and architecture optimization
- **Schedule**: Weekly automated reviews
- **Key Focus**: Design patterns, scalability, architecture decisions
- **When It Helps**: Large architectural changes, design pattern violations

### [Worker Agent](worker-guide.md)  
- **Purpose**: Automated maintenance and routine development tasks
- **Schedule**: Daily maintenance cycles
- **Key Focus**: Automated fixes, dependency updates, code cleanup
- **When It Helps**: Routine maintenance, technical debt reduction

### [Refactor Agent](refactor-guide.md)
- **Purpose**: Automatic code organization and complexity reduction
- **Schedule**: Weekly or triggered by complexity thresholds
- **Key Focus**: Code structure improvement, pattern optimization
- **When It Helps**: High complexity files, code smells, maintainability issues

### [Backend Architect](backend-architect-guide.md)
- **Purpose**: Consultative architect for robust, scalable backend systems
- **Schedule**: On-demand for complex projects
- **Key Focus**: System architecture, microservices, API design
- **When It Helps**: New backend features, scalability planning, architecture decisions

### [GraphQL Architect](graphql-architect-guide.md)
- **Purpose**: World-class GraphQL architect for high-performance APIs
- **Schedule**: On-demand for API development
- **Key Focus**: Schema design, resolver optimization, federation
- **When It Helps**: GraphQL API development, performance optimization, complex queries

## Development Workflow Integration

### Typical Development Flow:
1. **Scanner Agent** identifies code changes and patterns
2. **Architect Agent** reviews design implications
3. **Backend/GraphQL Architect** handles API-specific concerns
4. **Worker Agent** implements routine improvements
5. **Refactor Agent** optimizes code structure
6. **Auditor Agent** verifies quality standards

### Common Triggering Scenarios:
- **New Feature Development**: Backend/GraphQL Architects activated
- **Code Complexity Issues**: Refactor Agent triggered automatically
- **Architecture Decisions**: Architect Agent provides strategic guidance
- **Daily Maintenance**: Worker Agent handles routine tasks
- **Performance Issues**: Specialized architects provide optimization

### Best Practices:
- Let agents run their scheduled cycles for optimal results
- Review agent suggestions before implementing major architectural changes
- Use on-demand agents for complex planning and decision-making
- Monitor agent recommendations to improve development practices

## Configuration

All development agents can be configured via their respective `config.yaml` files in `/config/agents/development/`. Key settings include:
- Complexity thresholds for automatic triggering
- File size limits for refactoring consideration
- Architecture review criteria
- Integration with development tools and workflows