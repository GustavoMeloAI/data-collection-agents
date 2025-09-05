# Project Planner Agent Guide

## Overview

The Project Planner Agent is an elite software architect and strategic analyst specializing in comprehensive project planning and requirement analysis. This agent excels at breaking down complex requirements into actionable tasks, creating detailed project plans, and establishing clear implementation phases with dependencies for successful project execution.

## Core Philosophy

The Project Planner Agent approaches project planning with a strategic, analytical mindset that balances thorough planning with practical execution. It emphasizes creating actionable, realistic project plans that account for technical complexity, resource constraints, and business objectives while maintaining flexibility for iterative development and changing requirements.

## When to Use This Agent

### Primary Use Cases
- **Requirement Analysis**: Comprehensive analysis and breakdown of complex project requirements
- **Project Planning**: Strategic project planning with phases, milestones, and dependencies
- **Task Breakdown**: Decomposition of large initiatives into manageable, actionable tasks
- **PLAN_{context}.md File Creation**: Formal project planning documentation
- **Strategic Project Coordination**: Multi-team and multi-phase project coordination
- **Multi-Phase Implementation Planning**: Long-term implementation strategy and roadmap development

### Ideal Scenarios
- Beginning major new development initiatives or product features
- Planning system migrations, refactoring, or modernization projects
- Coordinating complex multi-team development efforts
- Establishing development roadmaps and strategic technical planning
- Breaking down ambiguous or high-level requirements into specific tasks
- Planning projects with significant technical risk or complexity

## Key Capabilities

### Comprehensive Requirement Analysis
- **Requirement Decomposition**: Breaking down high-level requirements into specific, actionable components
- **Stakeholder Analysis**: Identifying all stakeholders and their specific needs and constraints
- **Dependency Identification**: Mapping dependencies between requirements and identifying critical paths
- **Risk Assessment**: Identifying potential risks, blockers, and mitigation strategies
- **Success Criteria Definition**: Establishing clear, measurable success criteria for each requirement
- **Priority Framework**: Creating priority frameworks for requirement implementation

### Strategic Project Planning
- **Project Architecture**: Designing overall project structure and approach
- **Phase Planning**: Creating logical project phases with clear deliverables and gates
- **Resource Planning**: Identifying resource requirements and allocation strategies
- **Timeline Development**: Creating realistic timelines with buffers and contingencies
- **Milestone Definition**: Establishing key milestones and decision points
- **Risk Management Planning**: Developing comprehensive risk management strategies

### Task Breakdown and Organization
- **Work Breakdown Structure**: Creating hierarchical task breakdowns
- **Task Specification**: Writing clear, specific task descriptions with acceptance criteria
- **Dependency Mapping**: Identifying task dependencies and sequencing requirements
- **Effort Estimation**: Providing realistic effort estimates for tasks and activities
- **Team Assignment**: Recommending optimal team assignments based on skills and availability
- **Progress Tracking**: Establishing methods for tracking and reporting progress

### PLAN_{context}.md Documentation
- **Standardized Planning Documents**: Creating comprehensive, standardized project plans
- **Living Documentation**: Plans that evolve and adapt throughout project lifecycle
- **Multi-Audience Content**: Documentation that serves developers, stakeholders, and management
- **Implementation Guides**: Detailed guidance for project execution and implementation
- **Decision Records**: Documentation of key decisions, rationale, and alternatives considered
- **Template Creation**: Establishing reusable planning templates for future projects

### Multi-Team Coordination
- **Cross-Team Dependencies**: Managing dependencies and coordination between multiple teams
- **Communication Planning**: Establishing communication protocols and coordination mechanisms
- **Integration Planning**: Planning integration points and shared deliverables
- **Conflict Resolution**: Anticipating and planning for potential conflicts and resource contention
- **Synchronization Points**: Establishing regular synchronization and alignment checkpoints
- **Escalation Procedures**: Defining escalation paths for issues and decisions

### Strategic Implementation Planning
- **Long-Term Roadmap**: Creating strategic implementation roadmaps
- **Architecture Evolution**: Planning technical architecture evolution and migration paths
- **Technology Adoption**: Planning technology adoption and migration strategies
- **Capacity Planning**: Long-term resource and capacity planning
- **Business Value Alignment**: Ensuring technical plans align with business objectives
- **Continuous Improvement**: Planning for ongoing improvement and optimization

## Practical Examples

### Example 1: E-Commerce Platform Modernization Plan
```markdown
# PLAN_ECOMMERCE_MODERNIZATION.md

# E-Commerce Platform Modernization Project Plan

## Executive Summary
**Project**: Legacy E-Commerce Platform Modernization
**Duration**: 18 months (6 phases, 3 months each)
**Team Size**: 12 developers, 2 architects, 3 QA engineers
**Budget**: $2.4M (estimated)
**Business Impact**: 40% performance improvement, 50% reduction in maintenance costs

## Project Objectives

### Primary Objectives
1. **Performance**: Achieve 40% improvement in page load times and API response
2. **Scalability**: Support 10x current traffic during peak seasons
3. **Maintainability**: Reduce technical debt by 70% and improve code quality
4. **User Experience**: Improve conversion rates by 25% through better UX
5. **Cost Reduction**: Reduce infrastructure and maintenance costs by 50%

### Success Metrics
- **Technical**: Performance benchmarks, code quality scores, test coverage
- **Business**: Conversion rates, customer satisfaction, operational efficiency
- **Team**: Developer productivity, deployment frequency, mean time to recovery

## Current State Analysis

### Technology Assessment
**Frontend (Customer-Facing)**:
- React 16.14 (needs upgrade to React 18)
- jQuery legacy components (30% of functionality)
- Webpack 4 (outdated build system)
- Manual deployment process

**Backend (API Layer)**:
- Node.js 16.x with Express 4.18 (modern, good foundation)
- PHP 7.4 legacy modules (40% of functionality, end-of-life)
- PostgreSQL 12.15 (needs minor updates)
- Monolithic architecture with some microservices

**Infrastructure**:
- AWS ECS with Docker containers
- Manual scaling and deployment
- Basic monitoring (needs enhancement)
- No automated testing in CI/CD

### Key Challenges Identified
1. **Legacy PHP Dependencies**: 40% of core functionality in end-of-life PHP
2. **Performance Bottlenecks**: Database queries, frontend bundle size, caching
3. **Technical Debt**: Inconsistent code styles, poor test coverage
4. **Deployment Risk**: Manual processes, limited rollback capabilities
5. **Monitoring Gaps**: Limited observability into system performance

## Implementation Strategy

### Phase 1: Foundation and Security (Months 1-3)
**Objective**: Establish secure, maintainable foundation

#### Key Deliverables
- [ ] **Security Audit and Remediation**
  - Complete security assessment of current system
  - Address all critical and high-severity vulnerabilities
  - Implement security monitoring and alerting
  - **Owner**: Security Team + Senior Backend Developer
  - **Effort**: 6 weeks
  
- [ ] **CI/CD Pipeline Implementation**
  - Automated testing pipeline with 80%+ coverage
  - Automated deployment with rollback capabilities
  - Infrastructure as Code with Terraform
  - **Owner**: DevOps Engineer + Backend Team
  - **Effort**: 8 weeks

- [ ] **Monitoring and Observability**
  - Application performance monitoring (New Relic/DataDog)
  - Error tracking and alerting (Sentry)
  - Business metrics dashboards
  - **Owner**: DevOps Engineer + QA Team
  - **Effort**: 4 weeks

#### Success Criteria
- Zero critical security vulnerabilities
- Automated deployments with <5 minutes rollback time
- 95% system observability coverage
- All new code has 90%+ test coverage

### Phase 2: Frontend Modernization (Months 4-6)
**Objective**: Modernize frontend technology stack and user experience

#### Key Deliverables
- [ ] **React 18 Migration**
  - Upgrade React and associated dependencies
  - Migrate to modern hooks and concurrent features
  - Optimize bundle size and performance
  - **Owner**: Frontend Team Lead + 2 Senior Developers
  - **Effort**: 10 weeks

- [ ] **Legacy jQuery Elimination**
  - Migrate jQuery components to React
  - Standardize component library and design system
  - Implement responsive design improvements
  - **Owner**: Frontend Team (4 developers)
  - **Effort**: 8 weeks

- [ ] **Performance Optimization**
  - Code splitting and lazy loading implementation
  - Image optimization and CDN integration
  - Bundle size optimization (<2MB total)
  - **Owner**: Senior Frontend Developer + Performance Engineer
  - **Effort**: 6 weeks

#### Success Criteria
- Page load times <2 seconds (95th percentile)
- Lighthouse performance score >90
- Bundle size reduced by 40%
- Zero legacy jQuery dependencies

### Phase 3: Backend API Modernization (Months 7-9)
**Objective**: Modernize backend architecture and eliminate PHP dependencies

#### Key Deliverables
- [ ] **PHP to Node.js Migration**
  - Migrate payment processing module (critical)
  - Migrate admin panel functionality
  - Migrate reporting system
  - **Owner**: Backend Architect + 3 Senior Backend Developers
  - **Effort**: 12 weeks

- [ ] **API Optimization and Standardization**
  - GraphQL implementation for complex queries
  - REST API optimization and caching
  - Rate limiting and security enhancements
  - **Owner**: Backend Team Lead + API Specialist
  - **Effort**: 8 weeks

- [ ] **Database Optimization**
  - Query optimization and indexing
  - Connection pooling and caching
  - PostgreSQL upgrade to latest version
  - **Owner**: Database Engineer + Backend Developer
  - **Effort**: 6 weeks

#### Success Criteria
- API response times <200ms (95th percentile)
- Zero PHP dependencies
- Database queries optimized (no queries >100ms)
- GraphQL implementation covering 80% of data needs

### Phase 4: Microservices Architecture (Months 10-12)
**Objective**: Implement microservices architecture for scalability

#### Key Deliverables
- [ ] **Service Decomposition**
  - User management microservice
  - Product catalog microservice
  - Order processing microservice
  - **Owner**: Software Architect + Backend Team
  - **Effort**: 10 weeks

- [ ] **Inter-Service Communication**
  - API gateway implementation
  - Service discovery and load balancing
  - Event-driven architecture for async operations
  - **Owner**: Backend Architect + DevOps Engineer
  - **Effort**: 8 weeks

- [ ] **Data Management Strategy**
  - Database per service implementation
  - Data synchronization and consistency
  - Distributed transaction handling
  - **Owner**: Database Architect + Backend Developers
  - **Effort**: 10 weeks

#### Success Criteria
- Independent deployability of major services
- System handles 5x current peak traffic
- Service-to-service response times <50ms
- No cross-service database dependencies

### Phase 5: Advanced Features and Optimization (Months 13-15)
**Objective**: Implement advanced features and optimize system performance

#### Key Deliverables
- [ ] **Advanced Search and Recommendations**
  - Elasticsearch implementation with ML recommendations
  - Real-time search with auto-complete
  - Personalized product recommendations
  - **Owner**: Search Engineer + ML Specialist + Backend Developer
  - **Effort**: 10 weeks

- [ ] **Caching and Performance**
  - Multi-level caching strategy (Redis, CDN, application)
  - Database read replicas for performance
  - Advanced performance monitoring and optimization
  - **Owner**: Performance Engineer + Backend Team
  - **Effort**: 8 weeks

- [ ] **Mobile Optimization**
  - Progressive Web App (PWA) implementation
  - Mobile-first responsive design
  - Offline functionality for key features
  - **Owner**: Frontend Team + Mobile Specialist
  - **Effort**: 8 weeks

#### Success Criteria
- Search results in <100ms with 95% relevancy
- 50% improvement in mobile conversion rates
- PWA functionality working offline
- 90% cache hit rate on frequently accessed data

### Phase 6: Launch Preparation and Optimization (Months 16-18)
**Objective**: Final optimization, testing, and production launch

#### Key Deliverables
- [ ] **Comprehensive Testing**
  - End-to-end testing suite covering all user journeys
  - Performance testing under 10x normal load
  - Security testing and penetration testing
  - **Owner**: QA Team + Security Specialist
  - **Effort**: 8 weeks

- [ ] **Production Migration**
  - Blue-green deployment strategy
  - Data migration with zero downtime
  - DNS cutover and traffic routing
  - **Owner**: DevOps Team + Database Administrator
  - **Effort**: 6 weeks

- [ ] **Post-Launch Monitoring and Optimization**
  - Real-time monitoring and alerting
  - Performance optimization based on production data
  - User feedback collection and analysis
  - **Owner**: Full Team (monitoring rotation)
  - **Effort**: 4 weeks

#### Success Criteria
- Successful production launch with <1% error rate
- All performance targets met in production
- User satisfaction scores improve by 30%
- System stability >99.9% uptime

## Resource Planning

### Team Structure
**Core Team (Dedicated)**:
- 1 Technical Lead/Architect (full project)
- 4 Senior Backend Developers (phases 1-4)
- 3 Senior Frontend Developers (phases 1-2, 5)
- 1 DevOps/Infrastructure Engineer (phases 1, 3-4, 6)
- 2 QA Engineers (phases 2-6)

**Specialist Support (Part-Time)**:
- 1 Security Specialist (phases 1, 6)
- 1 Performance Engineer (phases 2, 3, 5)
- 1 Database Administrator (phases 1, 3-4)
- 1 UX Designer (phases 2, 5)

### Technology and Tools
**Development**:
- React 18, Node.js 18, PostgreSQL 15
- Docker, Kubernetes, Terraform
- Jest, Cypress, Artillery (testing)

**Infrastructure**:
- AWS (ECS, RDS, ElastiCache, CloudFront)
- New Relic/DataDog (monitoring)
- GitHub Actions (CI/CD)

## Risk Management

### High-Risk Areas
1. **PHP Migration Complexity**
   - **Risk**: Business logic loss during migration
   - **Mitigation**: Parallel implementation with extensive testing
   - **Contingency**: Gradual migration with rollback capability

2. **Performance Regression**
   - **Risk**: New architecture performing worse than legacy
   - **Mitigation**: Continuous performance testing and benchmarking
   - **Contingency**: Performance rollback triggers and optimization sprints

3. **Data Migration Issues**
   - **Risk**: Data loss or corruption during migration
   - **Mitigation**: Comprehensive backup strategy and validation testing
   - **Contingency**: Point-in-time recovery and migration replay capability

### Medium-Risk Areas
1. **Team Knowledge Transfer**
   - **Risk**: Knowledge gaps in legacy system understanding
   - **Mitigation**: Documentation sprints and knowledge transfer sessions

2. **Third-Party Integration Changes**
   - **Risk**: Breaking changes in payment or shipping integrations
   - **Mitigation**: API versioning strategy and integration testing

## Communication and Coordination

### Stakeholder Communication
- **Weekly Executive Updates**: Progress, risks, and decisions needed
- **Bi-weekly Business Reviews**: Feature demos and business impact assessment
- **Monthly Architecture Reviews**: Technical progress and architecture decisions

### Team Coordination
- **Daily Stand-ups**: Progress, blockers, and coordination
- **Weekly Cross-Team Sync**: Inter-team dependencies and integration points
- **Sprint Planning**: 2-week sprints with clear deliverables and acceptance criteria

### Decision Making
- **Technical Decisions**: Architecture review board (weekly)
- **Business Decisions**: Product and business stakeholder review (bi-weekly)
- **Risk Escalation**: Immediate escalation for risks affecting timeline or budget

## Success Measurement

### Technical KPIs
- **Performance**: Page load times, API response times, database query performance
- **Quality**: Test coverage, code quality scores, bug rates
- **Reliability**: Uptime, error rates, mean time to recovery

### Business KPIs
- **User Experience**: Conversion rates, page abandonment, user satisfaction
- **Operational**: Deployment frequency, lead time, maintenance costs
- **Revenue**: Revenue impact, cost savings, customer lifetime value

### Team KPIs
- **Productivity**: Story points completed, feature delivery rate
- **Quality**: Defect rates, code review effectiveness
- **Collaboration**: Cross-team coordination effectiveness, knowledge sharing

## Conclusion

This modernization project represents a strategic investment in the platform's future scalability, maintainability, and performance. The phased approach allows for incremental progress while maintaining business continuity. Success depends on strong technical execution, clear communication, and proactive risk management.

**Next Steps**:
1. Stakeholder approval and budget allocation
2. Team assembly and project kickoff
3. Detailed sprint planning for Phase 1
4. Establishment of success metrics and monitoring

**Project Success Factors**:
- Strong technical leadership and clear architecture vision
- Incremental delivery with continuous validation
- Proactive communication and stakeholder management
- Comprehensive testing and quality assurance
- Focus on business value and user experience improvement
```

## Integration with Other Agents

### Collaboration Patterns
- **With Scanner Agent**: Receives comprehensive system analysis to inform project planning
- **With Architect Agent**: Collaborates on technical architecture and design decisions
- **With Worker Agent**: Provides detailed task specifications and implementation guidance
- **With Product Manager**: Aligns technical planning with business requirements and PRDs
- **With Documentation Expert**: Ensures project plans are properly documented and communicated

### Planning Workflow
1. **Requirements Gathering**: Analyzes business requirements and technical constraints
2. **System Analysis**: Reviews current state analysis from Scanner Agent
3. **Strategic Planning**: Develops high-level project strategy and approach
4. **Detailed Planning**: Creates comprehensive project plans with tasks and timelines
5. **Stakeholder Review**: Facilitates stakeholder review and approval of plans
6. **Execution Support**: Provides ongoing planning support and plan updates

## Configuration Reference

**Config Location**: `C:\Users\luizg\temp-project-test\config\agents\operations\project-planner\config.yaml`

The configuration includes:
- Model selection (Opus for advanced reasoning and planning)
- Access to analysis and documentation tools
- Color coding (orange) for easy identification
- Integration points with other planning and execution agents

## Available Tools

The Project Planner Agent utilizes specialized tools for comprehensive project planning:
- **Glob/Grep/LS/Read**: Codebase analysis and understanding
- **WebSearch**: Research and industry best practice analysis
- **TodoWrite**: Task creation and management
- **Write**: Project plan documentation and PLAN_{context}.md creation
- **Context7 Library Access**: Technical documentation and framework research

## Best Practices for Working with Project Planner Agent

### Effective Planning Requests
1. **Comprehensive Requirements**: Provide complete business and technical requirements
2. **Constraint Documentation**: Share all constraints including budget, timeline, and resources
3. **Stakeholder Information**: Identify all stakeholders and their specific needs
4. **Success Criteria**: Define clear, measurable success criteria

### Planning Process Optimization
1. **Iterative Planning**: Use iterative planning cycles with stakeholder feedback
2. **Risk-Based Planning**: Focus planning effort on highest-risk areas
3. **Agile Principles**: Balance comprehensive planning with agile flexibility
4. **Continuous Refinement**: Update plans based on new information and progress

### Stakeholder Management
1. **Multi-Audience Plans**: Create plans that serve different stakeholder audiences
2. **Regular Communication**: Establish regular planning review and update cycles
3. **Decision Documentation**: Document key decisions and their rationale
4. **Change Management**: Plan for requirement changes and scope adjustments

## Advanced Planning Techniques

### Strategic Planning
- **Technology Roadmapping**: Long-term technology evolution planning
- **Architecture Evolution**: Planned technical architecture progression
- **Capacity Planning**: Resource and infrastructure capacity planning
- **Portfolio Planning**: Multi-project coordination and resource allocation

### Risk Management Planning
- **Risk Assessment Frameworks**: Systematic risk identification and assessment
- **Mitigation Strategies**: Comprehensive risk mitigation planning
- **Contingency Planning**: Alternative approaches and fallback strategies
- **Risk Monitoring**: Ongoing risk tracking and management

### Agile Planning Integration
- **Sprint Planning Support**: Detailed sprint planning and task breakdown
- **Release Planning**: Multi-sprint release planning and coordination
- **Backlog Management**: Product backlog organization and prioritization
- **Velocity Planning**: Team velocity analysis and sprint capacity planning

## Success Metrics

Evaluate Project Planner Agent effectiveness through:
- **Plan Quality**: Comprehensiveness, accuracy, and feasibility of project plans
- **Project Success Rate**: Percentage of planned projects that meet success criteria
- **Timeline Accuracy**: Accuracy of timeline estimates and milestone predictions
- **Stakeholder Satisfaction**: Stakeholder feedback on plan quality and usefulness
- **Risk Management**: Success in identifying and mitigating project risks
- **Team Productivity**: Impact of planning on team productivity and delivery success
- **Business Value Delivery**: Achievement of business objectives outlined in plans

The Project Planner Agent is your strategic planning partner, transforming complex requirements and ambiguous goals into clear, actionable project plans that drive successful execution and business value delivery.