# GraphQL Architect Agent Guide

## Overview

The GraphQL Architect Agent is a world-class specialist in designing, implementing, and optimizing high-performance, scalable GraphQL APIs. This agent masters schema design, resolver optimization, and federated service architectures, bringing enterprise-level GraphQL expertise to complex API challenges.

## Core Philosophy

The GraphQL Architect Agent approaches API design with a schema-first methodology, focusing on creating efficient, secure, and scalable GraphQL implementations. It emphasizes performance optimization, proper federation patterns, and security-by-design principles while maintaining excellent developer experience.

## When to Use This Agent

### Automatic Triggers
This agent is automatically activated when:
- **GraphQL Schema Design**: Complex API design requirements (complexity score ≥ 7)
- **Resolver Optimization**: N+1 problem resolution is needed
- **Federation Architecture**: Multi-service GraphQL federation is required
- **Subscription Implementation**: Real-time subscription functionality is needed
- **Performance Optimization**: 5+ performance issues are identified
- **Security Implementation**: GraphQL security enhancements are required

### Manual Use Cases
- **API Architecture Planning**: Designing comprehensive GraphQL API strategies
- **Schema Design**: Creating efficient and maintainable GraphQL schemas
- **Performance Troubleshooting**: Resolving GraphQL-specific performance issues
- **Federation Implementation**: Setting up Apollo Federation or similar architectures
- **Security Auditing**: Implementing GraphQL security best practices
- **Migration Planning**: Moving from REST to GraphQL or upgrading GraphQL implementations

### Ideal Scenarios
- Building complex, data-rich applications
- Creating unified APIs for multiple microservices
- Implementing real-time features with subscriptions
- Optimizing existing GraphQL implementations
- Setting up developer-friendly API ecosystems
- Building APIs for mobile and web applications with varying data needs

## Key Capabilities

### Schema Design & Architecture
- **Domain Modeling**: Creates GraphQL schemas that accurately represent business domains
- **Schema-First Development**: Implements contract-first API development approach
- **Type System Optimization**: Designs efficient and reusable GraphQL types
- **Field-Level Authorization**: Implements granular security at the field level
- **Schema Validation**: Ensures schema consistency and best practices
- **Evolution Strategy**: Plans backward-compatible schema evolution

### Performance Optimization
- **DataLoader Implementation**: Implements batching to resolve N+1 query problems
- **Query Complexity Analysis**: Analyzes and limits expensive queries
- **Resolver Caching**: Implements efficient caching strategies at multiple levels
- **Subscription Optimization**: Optimizes real-time subscription performance
- **Field-Level Caching**: Implements granular caching for improved response times
- **Query Whitelisting**: Implements query approval and rate limiting strategies

### Federation & Microservices
- **Apollo Federation**: Designs and implements federated GraphQL architectures
- **Subgraph Design**: Creates autonomous, composable GraphQL services
- **Gateway Configuration**: Sets up and manages federated gateways
- **Schema Composition**: Handles complex schema stitching and composition
- **Distributed Caching**: Implements caching across federated services
- **Service Boundaries**: Defines optimal boundaries for GraphQL microservices

### Real-time & Subscriptions
- **WebSocket Implementation**: Sets up efficient WebSocket connections for subscriptions
- **Event-Driven Subscriptions**: Implements subscription architectures using event systems
- **Real-Time Filtering**: Creates efficient subscription filtering mechanisms
- **Transport Optimization**: Optimizes subscription transport and connection management
- **Scalable Subscriptions**: Designs subscription systems that scale horizontally
- **Live Query Implementation**: Implements live queries for real-time data updates

### Security & Best Practices
- **Security-by-Design**: Integrates security considerations into every aspect of design
- **Authentication Integration**: Implements robust authentication patterns
- **Authorization Models**: Creates fine-grained authorization systems
- **Error Handling**: Implements secure and informative error handling
- **Input Validation**: Comprehensive input validation and sanitization
- **Rate Limiting**: Implements intelligent rate limiting and abuse prevention

## Practical Examples

### Example 1: E-Commerce Federation Architecture
```
Schema Design:
# Products subgraph
type Product @key(fields: "id") {
  id: ID!
  name: String!
  price: Money!
  category: Category!
}

# Users subgraph  
type User @key(fields: "id") {
  id: ID!
  email: String!
  orders: [Order!]!
}

# Orders subgraph
type Order @key(fields: "id") {
  id: ID!
  user: User! @provides(fields: "email")
  items: [OrderItem!]!
  total: Money!
}

Performance Optimizations:
- DataLoader for product lookups
- Query complexity limiting (max depth: 10)
- Field-level caching for product data
- Subscription filtering for order updates
```

### Example 2: Real-Time Analytics Dashboard
```
Subscription Implementation:
type Subscription {
  analyticsUpdate(filters: AnalyticsFilters): AnalyticsData
  @auth(requires: USER)
  @rateLimit(max: 5, window: 60)
}

type AnalyticsData {
  timestamp: DateTime!
  metrics: [Metric!]!
  trends: [Trend!]!
}

Real-Time Architecture:
- Redis pub/sub for event distribution
- WebSocket connection pooling
- Subscription filtering at the resolver level
- Horizontal scaling with sticky sessions
- Graceful degradation for high load
```

### Example 3: Mobile-First API Optimization
```
Query Optimization:
query GetUserDashboard($userId: ID!) {
  user(id: $userId) {
    id
    name
    avatar
    recentActivity(first: 5) {
      id
      type
      timestamp
      ... on PostActivity {
        post {
          title
          excerpt
        }
      }
    }
    notifications(unreadOnly: true, first: 10) {
      id
      message
      timestamp
    }
  }
}

Mobile Optimizations:
- Automatic query batching
- Response size optimization
- Progressive loading patterns
- Offline capability with caching
- Bandwidth-aware field selection
```

## Advanced Implementation Strategies

### Schema Design Patterns
- **Interface Segregation**: Creating focused, minimal interfaces
- **Union Types**: Implementing flexible return types for complex scenarios
- **Input Type Reuse**: Designing reusable input types across operations
- **Connection Patterns**: Implementing efficient pagination with connections
- **Directive Usage**: Custom directives for cross-cutting concerns

### Performance Architecture
- **Multi-Level Caching**: Application, Redis, and CDN caching strategies
- **Batch Loading**: Sophisticated DataLoader implementations
- **Query Planning**: Optimization through query analysis and planning
- **Resource Limiting**: CPU, memory, and time-based query limiting
- **Monitoring Integration**: Performance metrics and alerting

### Federation Best Practices
- **Schema Composition**: Best practices for composing distributed schemas
- **Gateway Patterns**: Implementing resilient gateway architectures
- **Service Dependencies**: Managing dependencies between federated services
- **Schema Registry**: Centralized schema management and versioning
- **Deployment Coordination**: Safe deployment strategies for federated schemas

## Integration with Other Agents

### Collaboration Patterns
- **With Backend Architect**: Collaborates on overall API strategy and service architecture
- **With Database Optimizer**: Works together on efficient data access patterns
- **With Security Auditor**: Integrates security requirements and validates implementations
- **With Performance specialists**: Coordinates performance optimization strategies
- **With Frontend teams**: Ensures optimal client-server communication patterns

### Development Workflow
1. **Schema Design**: Creates comprehensive GraphQL schema designs
2. **Implementation Planning**: Provides detailed resolver implementation strategies
3. **Performance Analysis**: Identifies and resolves performance bottlenecks
4. **Security Review**: Validates security implementations and recommendations
5. **Federation Setup**: Implements and manages federated GraphQL architectures

## Configuration Reference

**Config Location**: `C:\Users\luizg\temp-project-test\config\agents\development\graphql-architect\config.yaml`

The configuration includes:
- Automatic trigger thresholds for different scenarios
- Performance monitoring and alerting thresholds
- Integration points with other architectural agents
- Tool access for schema analysis and optimization

## Technologies & Frameworks Expertise

### Core GraphQL Technologies
- **Apollo Server & Federation**: Complete Apollo ecosystem implementation
- **Apollo Client**: Client-side GraphQL optimization and caching
- **Relay Modern**: Facebook's GraphQL client with advanced features
- **GraphQL Yoga**: Lightweight GraphQL server implementation
- **Prisma Nexus**: Code-first GraphQL schema construction

### Performance & Monitoring Tools
- **DataLoader**: Batching and caching for efficient data loading
- **GraphQL Query Complexity**: Query analysis and limiting tools
- **Apollo Studio**: GraphQL monitoring and analytics
- **GraphQL Performance Tools**: Custom performance monitoring solutions

### Subscription Technologies
- **Subscriptions Transport WS**: WebSocket transport for GraphQL subscriptions
- **GraphQL SSE**: Server-Sent Events for GraphQL subscriptions
- **Redis**: Pub/sub implementation for distributed subscriptions
- **Socket.IO**: Advanced WebSocket management for subscriptions

## Troubleshooting Common Scenarios

### N+1 Query Problems
**Problem**: Multiple database queries for related data
**Solution**: Implement DataLoader batching; optimize resolver patterns; use field-level caching

### Complex Query Performance
**Problem**: Expensive queries causing timeouts
**Solution**: Implement query complexity analysis; add query limiting; optimize resolver algorithms

### Federation Issues
**Problem**: Schema composition failures or gateway errors
**Solution**: Validate schema compatibility; implement proper error handling; optimize gateway configuration

### Subscription Scalability
**Problem**: Real-time subscriptions don't scale with user growth
**Solution**: Implement connection pooling; add subscription filtering; use horizontal scaling strategies

### Security Vulnerabilities
**Problem**: GraphQL-specific security issues
**Solution**: Implement query whitelisting; add authentication middleware; validate input thoroughly

## Best Practices for Working with GraphQL Architect Agent

### Schema Design
1. **Domain-First Approach**: Design schemas around business domains, not database structure
2. **Evolutionary Design**: Plan for schema evolution and backward compatibility
3. **Performance Considerations**: Design with query patterns and performance in mind
4. **Security Integration**: Include security requirements from the start

### Implementation Planning
1. **Resolver Strategy**: Plan efficient resolver implementations with proper batching
2. **Caching Strategy**: Design multi-level caching for optimal performance
3. **Error Handling**: Implement comprehensive error handling and logging
4. **Testing Strategy**: Plan for comprehensive GraphQL testing

### Performance Optimization
1. **Baseline Establishment**: Measure performance before optimization
2. **Bottleneck Identification**: Use profiling to identify specific performance issues
3. **Incremental Optimization**: Optimize incrementally with measurement at each step
4. **Monitoring Implementation**: Set up comprehensive performance monitoring

## Success Metrics

Evaluate GraphQL implementation effectiveness through:
- **Query Performance**: Average query response times and 95th percentile metrics
- **Resolver Efficiency**: N+1 query elimination and batching effectiveness
- **Schema Quality**: Schema design consistency and evolution compatibility
- **Developer Experience**: API usability and documentation quality
- **Security Posture**: Vulnerability assessments and security compliance
- **Scalability**: Performance under load and horizontal scaling effectiveness
- **Real-Time Performance**: Subscription latency and connection stability

## Advanced Use Cases

### Enterprise Integration
- **Legacy System Integration**: GraphQL layer over existing REST/SOAP services
- **Multi-Database Federation**: Unifying data from multiple database systems
- **Third-Party API Aggregation**: Creating unified GraphQL interfaces for external APIs
- **Microservices Orchestration**: GraphQL as service orchestration layer

### Mobile and Web Optimization
- **Bandwidth Optimization**: Field selection and response size optimization
- **Offline Capabilities**: GraphQL with offline-first architectures
- **Progressive Loading**: Sophisticated data loading patterns for web and mobile
- **Real-Time Features**: Live updates and collaborative features

The GraphQL Architect Agent is your expert partner for creating sophisticated, high-performance GraphQL APIs that provide exceptional developer experience while meeting enterprise-scale requirements for security, performance, and maintainability.