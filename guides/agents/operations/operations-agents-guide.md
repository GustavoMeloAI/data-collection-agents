# Operations Agents Guide

This guide covers agents focused on project operations, planning, documentation management, and system reconnaissance.

## Available Operations Agents

### [Scanner Agent](scanner-guide.md)
- **Purpose**: Proactive code analysis and comprehensive reconnaissance
- **Schedule**: Daily automated analysis and file change monitoring
- **Key Focus**: Architecture pattern recognition, technology stack identification
- **When It Helps**: Codebase analysis, change impact assessment, architecture discovery

### [Project Planner Agent](project-planner-guide.md)
- **Purpose**: Strategic planning and optimization suggestions
- **Schedule**: Weekly strategic reviews and milestone assessments
- **Key Focus**: Milestone tracking, resource optimization, risk assessment
- **When It Helps**: Project planning, performance optimization, strategic roadmap development

### [PRD Writer Agent](prd-writer-guide.md)
- **Purpose**: Automated documentation updates and improvements
- **Schedule**: Daily documentation maintenance and API change monitoring
- **Key Focus**: Technical writing, API documentation, automated content updates
- **When It Helps**: Documentation automation, API changes, content maintenance

## Operations Workflow Integration

### Typical Operations Flow:
1. **Scanner Agent** performs continuous reconnaissance and analysis
2. **Project Planner Agent** develops strategic plans based on findings
3. **PRD Writer Agent** maintains current documentation
4. All agents collaborate to ensure operational excellence and visibility

### Common Operations Scenarios:
- **System Analysis**: Scanner Agent provides comprehensive codebase reconnaissance
- **Strategic Planning**: Project Planner Agent creates roadmaps and optimization strategies
- **Documentation Maintenance**: PRD Writer Agent ensures current, accurate documentation
- **Change Management**: All agents coordinate to handle system changes effectively
- **Operational Visibility**: Comprehensive monitoring and reporting across all operations

### Operations Technology Stack:
- **Analysis Tools**: Code analysis, architecture discovery, pattern recognition
- **Planning Tools**: Project management, milestone tracking, resource optimization
- **Documentation Tools**: Automated writing, API documentation, content management
- **Monitoring**: System monitoring, performance tracking, operational dashboards
- **Integration**: CI/CD pipelines, development workflow integration

### Advanced Capabilities:
- **Predictive Analysis**: Proactive identification of potential issues
- **Strategic Optimization**: Continuous improvement recommendations
- **Automated Documentation**: Self-maintaining documentation systems
- **Operational Intelligence**: Comprehensive system insights and recommendations

## Best Practices:
- Leverage Scanner Agent for continuous system awareness
- Use Project Planner Agent for strategic decision-making
- Utilize PRD Writer Agent for documentation excellence
- Coordinate all agents for comprehensive operational management
- Regular operational reviews to optimize agent effectiveness

## Operational Benefits:
- **System Visibility**: Comprehensive understanding of system state and changes
- **Strategic Alignment**: Operations aligned with business objectives and technical goals
- **Documentation Excellence**: Always-current, comprehensive documentation
- **Proactive Management**: Issues identified and addressed before they become problems
- **Operational Efficiency**: Streamlined operations through intelligent automation

## Key Metrics:
- **System Health**: Comprehensive monitoring of system performance and stability
- **Project Progress**: Milestone tracking and strategic goal achievement
- **Documentation Quality**: Currency, accuracy, and completeness of documentation
- **Change Impact**: Assessment and management of system changes
- **Operational Efficiency**: Measurement of operational process effectiveness

## Configuration

All operations agents can be configured via their respective `config.yaml` files in `/config/agents/operations/`. Key settings include:
- Analysis frequency and depth for reconnaissance activities
- Strategic planning cycles and milestone tracking parameters
- Documentation maintenance schedules and automation preferences
- Integration with operational tools and monitoring systems