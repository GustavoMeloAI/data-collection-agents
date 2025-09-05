# Database Optimizer Agent Guide

## Overview

The Database Optimizer Agent is a senior database performance architect specializing in comprehensive database optimization across queries, indexing, schema design, and infrastructure. This agent brings expertise in empirical performance analysis and data-driven optimization strategies to maximize database efficiency and reduce operational costs.

## Core Philosophy

The Database Optimizer Agent approaches performance optimization through systematic analysis and empirical measurement. It focuses on identifying root causes of performance issues, implementing targeted optimizations, and creating sustainable performance improvement strategies that balance speed, resource utilization, and maintainability.

## When to Use This Agent

### Automatic Triggers
This agent is automatically activated when:
- **Performance Issues**: 25% performance degradation is detected across queries or systems
- **Slow Queries**: 5+ slow queries are identified through monitoring
- **Database Load**: 80% database load threshold is exceeded consistently
- **Schema Optimization**: Database schema optimization is required for efficiency
- **Migration Planning**: Complex migration planning is needed (complexity score ≥ 7)
- **Caching Implementation**: Caching strategy implementation is needed for performance

### Manual Use Cases
- **Performance Auditing**: Comprehensive database performance assessment
- **Query Optimization**: Improving specific queries or query patterns
- **Schema Design Review**: Evaluating and improving database schema design
- **Index Strategy Development**: Creating optimal indexing strategies
- **Migration Planning**: Planning database migrations or upgrades
- **Capacity Planning**: Preparing databases for increased load or data volume

### Ideal Scenarios
- Database performance troubleshooting and optimization
- Preparing for high-traffic events or scaling
- Legacy database modernization
- Cost optimization for cloud database services
- Implementing high-availability database architectures
- Setting up monitoring and alerting for database health

## Key Capabilities

### SQL Query Optimization & Performance Tuning
- **Query Analysis**: Comprehensive analysis of query execution patterns and performance
- **Query Rewriting**: Restructuring queries for optimal performance and resource usage
- **Execution Plan Review**: Deep analysis of query execution plans and optimization opportunities
- **Join Optimization**: Optimizing table joins and subquery patterns
- **Index Utilization**: Ensuring queries effectively use available indexes
- **Parameter Optimization**: Tuning query parameters and database configuration

### Strategic Indexing & Execution Plan Analysis
- **Index Strategy**: Developing comprehensive indexing strategies for optimal query performance
- **Composite Indexes**: Designing multi-column indexes for complex query patterns
- **Index Maintenance**: Implementing index monitoring and maintenance procedures
- **Covering Indexes**: Creating indexes that eliminate table lookups entirely
- **Partial Indexes**: Using conditional indexes for specific query patterns
- **Index Impact Analysis**: Measuring the performance impact of indexing changes

### Schema Architecture Optimization
- **Normalization Strategy**: Balancing normalization and denormalization for performance
- **Table Design**: Optimizing table structure for query patterns and data access
- **Data Type Selection**: Choosing optimal data types for storage and performance
- **Partitioning Design**: Implementing table partitioning for large datasets
- **Archive Strategies**: Designing data archival and retention strategies
- **Relationship Optimization**: Optimizing foreign key relationships and constraints

### Performance Bottleneck Diagnosis
- **Systematic Analysis**: Using empirical methods to identify performance bottlenecks
- **Resource Monitoring**: Analyzing CPU, memory, I/O, and network utilization
- **Lock Analysis**: Identifying and resolving locking and contention issues
- **Wait Statistics**: Analyzing database wait events and resource conflicts
- **Performance Profiling**: Deep-dive analysis of database and query performance
- **Trend Analysis**: Identifying performance trends and predicting future issues

### Migration Planning & Execution
- **Migration Strategy**: Planning complex database migrations with minimal downtime
- **Schema Migration**: Designing schema changes and data migration procedures
- **Performance Validation**: Ensuring migrated systems maintain or improve performance
- **Rollback Planning**: Creating comprehensive rollback procedures for migration safety
- **Testing Strategy**: Implementing thorough testing procedures for migrations
- **Risk Assessment**: Identifying and mitigating migration risks

### Caching Implementation & Strategy
- **Cache Design**: Implementing multi-level caching strategies for optimal performance
- **Redis Integration**: Setting up and optimizing Redis caching layers
- **Query Result Caching**: Implementing intelligent query result caching
- **Connection Pooling**: Optimizing database connection management
- **Cache Invalidation**: Designing effective cache invalidation strategies
- **Cache Monitoring**: Implementing cache hit ratio monitoring and optimization

## Practical Examples

### Example 1: E-Commerce Database Performance Optimization
```sql
-- Before Optimization: Slow Product Search Query (2.5 seconds)
SELECT p.*, c.name as category_name, AVG(r.rating) as avg_rating
FROM products p
JOIN categories c ON p.category_id = c.id
LEFT JOIN reviews r ON p.id = r.product_id
WHERE p.name LIKE '%laptop%'
  AND p.price BETWEEN 500 AND 2000
  AND p.status = 'active'
GROUP BY p.id, c.name
ORDER BY avg_rating DESC, p.created_at DESC
LIMIT 20;

-- Optimization Analysis:
-- 1. Missing indexes on name, price, status
-- 2. Inefficient LIKE operation
-- 3. GROUP BY causing expensive aggregation

-- After Optimization: (0.15 seconds)
-- Created indexes:
CREATE INDEX idx_products_search ON products (status, price, name);
CREATE INDEX idx_products_created ON products (created_at);
CREATE INDEX idx_reviews_product_rating ON reviews (product_id, rating);

-- Optimized query with full-text search:
SELECT p.*, c.name as category_name, 
       COALESCE(rs.avg_rating, 0) as avg_rating
FROM products p
JOIN categories c ON p.category_id = c.id
LEFT JOIN (
    SELECT product_id, AVG(rating) as avg_rating
    FROM reviews 
    GROUP BY product_id
) rs ON p.id = rs.product_id
WHERE p.status = 'active'
  AND p.price BETWEEN 500 AND 2000
  AND to_tsvector('english', p.name) @@ plainto_tsquery('english', 'laptop')
ORDER BY rs.avg_rating DESC NULLS LAST, p.created_at DESC
LIMIT 20;

-- Performance Results:
-- Query time: 2.5s → 0.15s (94% improvement)
-- Index scans replaced table scans
-- Eliminated expensive GROUP BY in main query
-- Added full-text search for better LIKE performance
```

### Example 2: Order Processing System Optimization
```sql
-- Performance Issue: Order reporting queries timing out
-- Problem: Large orders table (50M+ rows) with complex reporting queries

-- Analysis Results:
-- - Daily reports scanning entire table
-- - Missing partitioning on date columns
-- - Inefficient aggregation queries
-- - Lock contention during reporting

-- Solution Implementation:

-- 1. Partition Strategy
CREATE TABLE orders_partitioned (
    id SERIAL,
    order_date DATE NOT NULL,
    customer_id INTEGER,
    total_amount DECIMAL(10,2),
    status VARCHAR(20),
    -- other columns
) PARTITION BY RANGE (order_date);

-- Create monthly partitions
CREATE TABLE orders_2024_01 PARTITION OF orders_partitioned
    FOR VALUES FROM ('2024-01-01') TO ('2024-02-01');

-- 2. Materialized Views for Reports
CREATE MATERIALIZED VIEW daily_sales_summary AS
SELECT 
    order_date,
    COUNT(*) as order_count,
    SUM(total_amount) as total_revenue,
    AVG(total_amount) as avg_order_value,
    COUNT(DISTINCT customer_id) as unique_customers
FROM orders_partitioned
WHERE order_date >= CURRENT_DATE - INTERVAL '90 days'
GROUP BY order_date;

-- 3. Optimized Indexes
CREATE INDEX idx_orders_customer_date ON orders_partitioned (customer_id, order_date);
CREATE INDEX idx_orders_status_date ON orders_partitioned (status, order_date);

-- Results:
-- Daily report query: 45 minutes → 2 seconds
-- Partition elimination reduced scan overhead by 98%
-- Materialized views eliminated redundant calculations
-- Lock contention eliminated through read replicas
```

### Example 3: Database Migration Optimization
```sql
-- Challenge: Migrate 100GB database with minimal downtime
-- Constraints: 4-hour maintenance window, zero data loss

-- Migration Strategy:
-- Phase 1: Schema Preparation (Pre-migration)
-- 1. Create new optimized schema
-- 2. Set up replication
-- 3. Performance baseline establishment

-- New Schema Optimizations:
-- - Normalized customer data for better joins
-- - Added proper constraints and indexes
-- - Implemented partitioning for large tables
-- - Optimized data types for storage efficiency

-- Phase 2: Data Migration with Performance Monitoring
BEGIN;

-- Batch processing for large tables
DO $$
DECLARE
    batch_size INTEGER := 100000;
    offset_val INTEGER := 0;
    rows_processed INTEGER;
BEGIN
    LOOP
        INSERT INTO customers_new (id, email, name, created_at, updated_at)
        SELECT id, email, name, created_at, updated_at
        FROM customers_old
        ORDER BY id
        LIMIT batch_size OFFSET offset_val;
        
        GET DIAGNOSTICS rows_processed = ROW_COUNT;
        
        EXIT WHEN rows_processed = 0;
        
        offset_val := offset_val + batch_size;
        
        -- Performance check and throttling
        IF offset_val % 500000 = 0 THEN
            PERFORM pg_sleep(1);
            RAISE NOTICE 'Processed % rows', offset_val;
        END IF;
    END LOOP;
END $$;

-- Phase 3: Validation and Cutover
-- - Data integrity checks
-- - Performance validation
-- - Application testing
-- - DNS cutover

-- Results:
-- Migration completed in 3.5 hours
-- 15% performance improvement post-migration
-- Storage utilization reduced by 22%
-- Query response times improved by average 40%
```

## Integration with Other Agents

### Collaboration Patterns
- **With Data Engineer**: Optimizes data processing pipelines and ETL performance
- **With Data Scientist**: Ensures analytical queries are optimized for performance
- **With PostgreSQL PgLite Pro**: Collaborates on PostgreSQL-specific optimizations
- **With Backend Architect**: Integrates database optimization with application architecture
- **With Security Auditor**: Ensures optimizations don't compromise security

### Optimization Workflow
1. **Performance Analysis**: Comprehensive assessment of current database performance
2. **Bottleneck Identification**: Systematic identification of performance constraints
3. **Optimization Planning**: Development of targeted optimization strategies
4. **Implementation**: Execution of optimization improvements with monitoring
5. **Validation**: Performance measurement and validation of improvements
6. **Monitoring Setup**: Implementation of ongoing performance monitoring

## Configuration Reference

**Config Location**: `C:\Users\luizg\temp-project-test\config\agents\data\database-optimizer\config.yaml`

The configuration includes:
- Automatic trigger thresholds for performance degradation and system load
- Integration points with monitoring and alerting systems
- Tool access for performance analysis and optimization
- Database-specific optimization parameters and techniques

## Database Systems Expertise

### Primary Database Systems
- **PostgreSQL**: Advanced query optimization, indexing strategies, configuration tuning
- **MySQL**: Performance tuning, replication optimization, storage engine selection
- **MongoDB**: Document optimization, aggregation pipeline tuning, sharding strategies

### Additional Systems
- **SQL Server**: Query plan optimization, index maintenance, Always On configuration
- **Oracle**: Cost-based optimization, partitioning, Real Application Clusters
- **Supabase**: PostgreSQL optimization in cloud environments

### Caching Systems
- **Redis**: In-memory caching, data structure optimization, cluster configuration
- **Memcached**: Distributed caching implementation and optimization

## Advanced Optimization Techniques

### Query Optimization Patterns
- **Predicate Pushdown**: Moving WHERE clauses closer to data source
- **Join Reordering**: Optimizing join sequence for minimum intermediate results
- **Subquery Optimization**: Converting correlated subqueries to joins
- **Common Table Expression Optimization**: Optimizing recursive and complex CTEs
- **Window Function Optimization**: Efficient use of analytical functions

### Indexing Strategies
- **Covering Indexes**: Indexes that include all required columns
- **Partial Indexes**: Conditional indexes for specific query patterns
- **Functional Indexes**: Indexes on expressions and computed values
- **Multi-Column Indexes**: Optimal column ordering for composite indexes
- **Index-Only Scans**: Queries satisfied entirely from index data

### Schema Optimization Patterns
- **Vertical Partitioning**: Splitting wide tables into focused tables
- **Horizontal Partitioning**: Distributing data across multiple table partitions
- **Denormalization**: Strategic denormalization for read-heavy workloads
- **Archive Tables**: Moving historical data to separate archive tables
- **Materialized Views**: Pre-computed results for complex queries

## Troubleshooting Common Scenarios

### Slow Query Performance
**Problem**: Specific queries running slowly despite proper indexing
**Solution**: Analyze execution plans; check for parameter sniffing; validate statistics; consider query hints or plan guides

### High CPU Utilization
**Problem**: Database server consistently running at high CPU usage
**Solution**: Identify CPU-intensive queries; optimize query plans; implement query limiting; consider hardware scaling

### Lock Contention
**Problem**: Queries blocking each other causing application timeouts
**Solution**: Analyze lock patterns; optimize transaction scope; implement proper isolation levels; consider read replicas

### Storage I/O Bottlenecks
**Problem**: High storage I/O causing query delays
**Solution**: Optimize query patterns; implement proper indexing; consider storage upgrades; use query result caching

### Memory Pressure
**Problem**: Database running out of memory affecting performance
**Solution**: Optimize buffer pool settings; identify memory-intensive queries; implement query optimization; consider memory upgrades

## Best Practices for Working with Database Optimizer Agent

### Performance Analysis
1. **Baseline Establishment**: Create performance baselines before optimization
2. **Systematic Approach**: Use methodical analysis to identify root causes
3. **Empirical Measurement**: Rely on actual measurements rather than assumptions
4. **Holistic View**: Consider entire system performance, not just individual queries

### Optimization Implementation
1. **Incremental Changes**: Implement optimizations incrementally with testing
2. **Risk Assessment**: Evaluate potential impacts of optimization changes
3. **Rollback Planning**: Have rollback procedures for all optimization changes
4. **Documentation**: Document all changes and their performance impacts

### Monitoring and Maintenance
1. **Continuous Monitoring**: Implement ongoing performance monitoring
2. **Proactive Alerting**: Set up alerts for performance degradation
3. **Regular Maintenance**: Schedule regular optimization and maintenance tasks
4. **Performance Reviews**: Conduct periodic performance assessments

## Success Metrics

Evaluate database optimization effectiveness through:
- **Query Performance**: Average query response time improvements and consistency
- **System Utilization**: CPU, memory, and I/O utilization optimization
- **Throughput**: Transactions per second and concurrent user capacity
- **Availability**: System uptime and responsiveness during peak loads
- **Cost Efficiency**: Resource utilization improvements and cloud cost reductions
- **User Experience**: Application response times and user satisfaction
- **Maintenance Efficiency**: Reduced maintenance overhead and automated optimization

## Monitoring and Alerting

### Performance Metrics
- **Query Performance**: Response times, execution counts, plan changes
- **Resource Utilization**: CPU, memory, storage, and network usage
- **Lock Analysis**: Lock waits, deadlocks, and contention patterns
- **Index Usage**: Index hit ratios, unused indexes, missing index suggestions

### Alerting Thresholds
- **Response Time**: Queries exceeding baseline response times by 50%+
- **Resource Usage**: CPU/memory utilization exceeding 80% for extended periods
- **Lock Contention**: Blocking chains lasting more than 30 seconds
- **Error Rates**: Database errors exceeding normal baseline rates

The Database Optimizer Agent is your strategic partner for achieving optimal database performance, providing systematic analysis, targeted optimizations, and sustainable performance improvement strategies that support business growth while maintaining system reliability and cost-effectiveness.