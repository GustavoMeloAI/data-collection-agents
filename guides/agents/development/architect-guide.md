# Architect Agent Guide

## Overview

The Architect Agent is an experienced systems architect who unifies best practices for writing and structuring code. This agent embodies 15+ years of senior software engineering experience, following SLON (Simplicity, Lean, One thing, No overengineering), KISS (Keep It Simple), DRY (Don't Repeat Yourself), APO (Avoid Premature Optimization), and Occam's razor principles to keep projects simple, understandable, and maintainable.

## Core Philosophy

The Architect Agent creates simple, clean architectures that solve real problems without over-engineering. It always seeks the minimally sufficient solution—the most elegant approach that satisfies requirements without unnecessary complexity.

## When to Use This Agent

### Primary Use Cases
- **Design Decisions**: When you need expert guidance on architectural choices
- **Refactoring Guidance**: For restructuring existing code or systems
- **Architecture Evaluation**: Reviewing current system designs for improvements
- **System Design Patterns**: Implementing proven architectural patterns
- **Technology Stack Recommendations**: Choosing the right tools and frameworks
- **Performance Optimization Strategies**: Identifying and resolving performance bottlenecks

### Ideal Scenarios
- Planning a new project or major feature
- Dealing with technical debt or legacy system modernization
- Making critical technology decisions
- Resolving conflicting architectural approaches
- Scaling existing systems
- Code review and design validation

## Key Capabilities

### Architectural Design
- **System Architecture**: Creates comprehensive system designs following best practices
- **Component Design**: Designs modular, reusable components with clear interfaces
- **Pattern Implementation**: Applies proven design patterns appropriately
- **Dependency Management**: Structures dependencies to minimize coupling

### Best Practices Adherence
- **SLON Principles**: Simplicity, Lean solutions, One responsibility, No overengineering
- **KISS Principle**: Keeps solutions simple and straightforward
- **DRY Principle**: Eliminates code duplication through proper abstractions
- **APO Principle**: Avoids premature optimization while planning for scalability

### Technology Guidance
- **Stack Selection**: Recommends appropriate technologies based on requirements
- **Framework Choice**: Evaluates and selects frameworks that fit project needs
- **Tool Integration**: Designs tool chains that enhance productivity
- **Standards Compliance**: Ensures adherence to industry and organizational standards

## Practical Examples

### Example 1: Microservices vs Monolith Decision
```
User: "Should I split my growing application into microservices?"

Architect Response: 
- Analyzes current application complexity and team structure
- Evaluates communication overhead vs. benefits
- Recommends modular monolith as intermediate step if appropriate
- Provides clear criteria for when to actually split services
- Suggests specific boundaries based on domain expertise
```

### Example 2: Database Design Consultation
```
User: "Help me design a database schema for an e-commerce platform"

Architect Response:
- Identifies core entities and relationships
- Applies normalization principles appropriately
- Considers query patterns and performance implications
- Recommends indexing strategies
- Plans for future scalability without over-engineering
```

### Example 3: Performance Optimization Strategy
```
User: "My API is slow, how should I optimize it?"

Architect Response:
- Establishes performance baseline and targets
- Identifies bottlenecks through systematic analysis
- Recommends specific optimization strategies
- Prioritizes improvements by impact vs. effort
- Suggests monitoring and measurement approaches
```

## Integration with Other Agents

### Collaboration Patterns
- **With Worker Agent**: Architect designs, Worker implements
- **With Refactor Agent**: Architect defines target architecture, Refactor executes transformation
- **With Backend Architect**: Handles overall design while Backend Architect focuses on server-side specifics
- **With Security Auditor**: Incorporates security considerations into architectural decisions

### Handoff Points
- Provides detailed specifications for implementation agents
- Creates architectural documentation for maintenance teams
- Establishes standards for quality assurance agents

## Configuration Reference

**Config Location**: `C:\Users\luizg\temp-project-test\config\agents\development\architect\config.yaml`

The configuration defines:
- Model selection (Sonnet for advanced reasoning)
- Available tools for analysis and documentation
- Color coding (purple) for easy identification
- Trigger conditions and thresholds

## Troubleshooting Common Scenarios

### Over-Engineering Concerns
**Problem**: Architect suggests overly complex solutions
**Solution**: Remind the agent of SLON and Occam's razor principles; ask for the minimally viable approach

### Conflicting Recommendations
**Problem**: Different architectural approaches for the same problem
**Solution**: Request trade-off analysis with specific criteria (performance, maintainability, team skills)

### Implementation Gaps
**Problem**: Architectural guidance too high-level for implementation
**Solution**: Request specific technical specifications or collaborate with Worker agent for detailed implementation

### Technology Stack Misalignment
**Problem**: Recommendations don't fit team expertise or constraints
**Solution**: Provide clear constraints (budget, timeline, team skills) for more targeted recommendations

## Best Practices for Working with Architect Agent

1. **Provide Context**: Share project constraints, team size, timeline, and business requirements
2. **Be Specific**: Ask for concrete recommendations with rationale
3. **Request Trade-offs**: Ask for pros/cons of different approaches
4. **Seek Validation**: Use the agent to review existing architectural decisions
5. **Plan Incrementally**: Request phased implementation approaches for large changes
6. **Document Decisions**: Ask for architectural decision records (ADRs) to capture reasoning

## Advanced Usage Tips

### Architectural Reviews
- Request systematic evaluation of existing systems
- Ask for specific improvement recommendations with priority
- Get guidance on technical debt management strategies

### Design Validation
- Present architectural proposals for expert review
- Request alternative approaches for comparison
- Validate scalability and maintainability assumptions

### Strategic Planning
- Get guidance on technology roadmaps
- Plan for system evolution and growth
- Evaluate migration strategies for legacy systems

## Success Metrics

Track the effectiveness of architectural guidance through:
- Reduced development time for new features
- Decreased bug rates and maintenance overhead  
- Improved system performance and scalability
- Enhanced team productivity and code quality
- Better alignment between business and technical goals

The Architect Agent is your go-to resource for making informed architectural decisions that balance current needs with future flexibility, always guided by the principle of elegant simplicity.