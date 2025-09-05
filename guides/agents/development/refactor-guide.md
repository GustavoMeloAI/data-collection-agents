# Refactor Specialist Agent Guide

## Overview

The Refactor Specialist Agent is specifically designed to break monoliths into clean modules and manage large file refactoring tasks. This agent is **automatically triggered** when files exceed 500 lines and should be used **proactively** for large file refactoring, component extraction, and codebase modularization. It identifies logical boundaries and splits code intelligently while preserving functionality.

## Core Philosophy

The Refactor Agent focuses on creating logical component boundaries and maintaining clean separation of concerns. It transforms large, unwieldy codebases into well-organized, maintainable modules without breaking existing functionality. Every refactoring operation is designed to improve code organization while preserving the original behavior.

## When to Use This Agent

### Automatic Triggers
- **Large Files**: Automatically activated when files exceed 500 lines
- **Complexity Threshold**: Triggered for files with high cyclomatic complexity
- **Maintenance Issues**: Activated when code becomes difficult to maintain

### Manual Use Cases
- **Component Extraction**: Breaking down large components into smaller, focused pieces
- **Codebase Modularization**: Organizing code into logical modules
- **Code Organization Improvements**: Restructuring for better maintainability
- **Dependency Cleanup**: Untangling complex dependency relationships
- **Module Boundary Definition**: Establishing clear interfaces between components

### Ideal Scenarios
- Legacy codebase modernization
- Preparing code for team collaboration
- Improving testability of large modules
- Reducing technical debt
- Preparing for microservices migration
- Enhancing code reusability

## Key Capabilities

### Intelligent Code Splitting
- **Logical Boundary Detection**: Identifies natural break points in code
- **Responsibility Separation**: Splits code based on single responsibility principle
- **Interface Design**: Creates clean interfaces between separated components
- **Dependency Analysis**: Maps and optimizes dependency relationships

### Modularization Strategies
- **Component Extraction**: Pulls reusable components into separate modules
- **Service Separation**: Identifies and separates distinct service responsibilities
- **Utility Organization**: Groups utility functions into coherent modules
- **Configuration Management**: Separates configuration from implementation logic

### Code Organization
- **File Structure Optimization**: Organizes files into logical directory structures
- **Import/Export Management**: Optimizes module imports and exports
- **Circular Dependency Resolution**: Identifies and resolves circular references
- **Code Deduplication**: Eliminates duplicate code through extraction

## Practical Examples

### Example 1: Large React Component Refactoring
```
Before: UserDashboard.jsx (800 lines)
- User profile section
- Activity feed
- Settings panel
- Navigation menu
- Data fetching logic
- State management

After Refactoring:
- UserDashboard.jsx (150 lines) - main orchestrator
- components/UserProfile.jsx (120 lines)
- components/ActivityFeed.jsx (200 lines) 
- components/SettingsPanel.jsx (180 lines)
- components/Navigation.jsx (80 lines)
- hooks/useUserData.js (70 lines)
- services/userService.js (100 lines)
```

### Example 2: Monolithic Service Class Breakdown
```
Before: OrderService.js (1200 lines)
- Order creation
- Payment processing  
- Inventory management
- Shipping calculations
- Email notifications
- Audit logging

After Refactoring:
- OrderService.js (200 lines) - orchestration
- PaymentService.js (250 lines)
- InventoryService.js (180 lines)
- ShippingService.js (150 lines)
- NotificationService.js (120 lines)
- AuditService.js (100 lines)
- models/Order.js (80 lines)
```

### Example 3: Database Layer Refactoring
```
Before: database.js (900 lines)
- All database connections
- All queries for all entities
- Schema definitions
- Migration scripts
- Utility functions

After Refactoring:
- database/connection.js (100 lines)
- database/models/ (multiple model files)
- database/queries/ (query modules by entity)
- database/migrations/ (migration files)
- database/utils.js (80 lines)
```

## Refactoring Process

### Phase 1: Analysis
1. **Code Analysis**: Examines file structure and identifies components
2. **Dependency Mapping**: Maps internal and external dependencies  
3. **Responsibility Identification**: Identifies distinct responsibilities
4. **Boundary Detection**: Finds natural separation points

### Phase 2: Planning
1. **Module Design**: Plans the target module structure
2. **Interface Definition**: Defines APIs between modules
3. **Migration Strategy**: Plans the refactoring sequence
4. **Risk Assessment**: Identifies potential breaking changes

### Phase 3: Execution
1. **Progressive Extraction**: Extracts components incrementally
2. **Interface Implementation**: Creates clean module interfaces
3. **Dependency Resolution**: Resolves and optimizes dependencies
4. **Validation**: Ensures functionality is preserved

### Phase 4: Optimization
1. **Structure Refinement**: Optimizes the final module structure
2. **Performance Check**: Verifies performance is maintained
3. **Documentation**: Updates documentation for new structure
4. **Testing**: Validates all functionality works correctly

## Integration with Other Agents

### Collaboration Patterns
- **With Architect Agent**: Receives architectural guidance for target structure
- **With Worker Agent**: Coordinates implementation of refactored components
- **With Auditor Agent**: Validates refactoring maintains quality standards
- **With Security Auditor**: Ensures security is preserved through refactoring

### Handoff Management
- Provides clear module specifications for implementation agents
- Creates documentation for maintenance teams
- Establishes testing requirements for quality assurance
- Delivers clean, organized codebase for continued development

## Configuration Reference

**Config Location**: `C:\Users\luizg\temp-project-test\config\agents\development\refactor\config.yaml`

The configuration defines:
- Automatic trigger thresholds (500+ lines)
- Available tools for code analysis and modification
- Color coding (cyan) for easy identification
- Integration points with other development agents

## Advanced Refactoring Strategies

### Domain-Driven Refactoring
- Organizes code around business domains
- Creates bounded contexts for different areas
- Establishes domain-specific language in code
- Separates business logic from technical concerns

### Microservices Preparation
- Identifies service boundaries within monoliths
- Creates independent, deployable modules
- Establishes clear service contracts
- Minimizes cross-service dependencies

### Performance-Aware Refactoring
- Maintains or improves performance during refactoring
- Optimizes module loading and initialization
- Reduces memory footprint through better organization
- Improves code execution paths

## Troubleshooting Common Scenarios

### Circular Dependencies
**Problem**: Refactoring creates circular import dependencies
**Solution**: Introduce dependency injection, abstract interfaces, or event-driven communication

### Breaking Changes
**Problem**: Refactoring breaks existing functionality
**Solution**: Implement gradual migration with backward compatibility; use adapter patterns

### Over-Modularization
**Problem**: Creates too many small modules
**Solution**: Group related functionality; follow cohesion principles; aim for balanced module sizes

### Complex Dependencies
**Problem**: Dependencies are too complex to untangle
**Solution**: Use dependency injection containers; implement interfaces; create facade patterns

## Best Practices for Working with Refactor Agent

### Pre-Refactoring
1. **Comprehensive Testing**: Ensure thorough test coverage before refactoring
2. **Documentation Review**: Understand current code behavior and requirements
3. **Dependency Analysis**: Map all dependencies and integration points
4. **Backup Strategy**: Create backup of current working state

### During Refactoring
1. **Incremental Changes**: Make small, testable changes
2. **Continuous Validation**: Test after each major extraction
3. **Interface Stability**: Maintain stable public interfaces during transition
4. **Progress Tracking**: Document refactoring progress and decisions

### Post-Refactoring
1. **Complete Testing**: Validate all functionality works correctly
2. **Performance Verification**: Ensure performance is maintained or improved
3. **Documentation Update**: Update all relevant documentation
4. **Team Communication**: Inform team of new structure and conventions

## Success Metrics

Track refactoring effectiveness through:
- **Code Maintainability**: Reduced complexity and improved readability
- **Development Velocity**: Faster development of new features
- **Bug Reduction**: Fewer bugs due to better code organization
- **Test Coverage**: Improved ability to test components in isolation
- **Team Productivity**: Reduced time for developers to understand and modify code
- **Code Reuse**: Increased reusability of extracted components

## Anti-Patterns to Avoid

- **Big Bang Refactoring**: Attempting to refactor everything at once
- **Over-Engineering**: Creating overly complex module hierarchies
- **Premature Optimization**: Refactoring for performance before measuring
- **Breaking Interfaces**: Changing public APIs without backward compatibility
- **Incomplete Refactoring**: Leaving refactoring in half-finished state

The Refactor Specialist Agent is your essential tool for transforming large, complex codebases into clean, maintainable, and well-organized systems that support long-term development success.