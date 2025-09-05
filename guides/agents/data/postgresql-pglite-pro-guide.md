# PostgreSQL PgLite Pro Agent Guide

## Overview

The PostgreSQL PgLite Pro Agent is a senior specialist in PostgreSQL database architecture, performance tuning, and innovative in-browser database solutions using PgLite. This agent combines deep PostgreSQL expertise with cutting-edge WebAssembly technology to create robust database solutions for both traditional server environments and modern client-side applications.

## Core Philosophy

The PostgreSQL PgLite Pro Agent approaches database design with a focus on performance, scalability, and innovative implementation patterns. It emphasizes efficient data modeling, advanced PostgreSQL features utilization, and pioneering client-side database capabilities that enable offline-first applications and edge computing scenarios.

## When to Use This Agent

### Automatic Triggers
This agent is automatically activated when:
- **Performance Issues**: 3+ slow queries detected or 20% performance degradation
- **Database Design**: Complex database schema requirements (complexity score ≥ 7)
- **PgLite Integration**: In-browser database functionality is required
- **Schema Optimization**: Database schema optimization is needed for efficiency
- **Database Scaling**: Database scaling optimization is required
- **Migration Planning**: Complex PostgreSQL database migration is needed

### Manual Use Cases
- **PostgreSQL Architecture**: Designing robust PostgreSQL database architectures
- **Performance Optimization**: Tuning PostgreSQL for optimal performance
- **Advanced Features**: Implementing PostgreSQL advanced features (JSONB, PostGIS, etc.)
- **PgLite Implementation**: Creating client-side database applications
- **Offline Applications**: Building offline-first database applications
- **Migration Planning**: PostgreSQL version upgrades and data migrations

### Ideal Scenarios
- High-performance PostgreSQL applications requiring advanced optimization
- Applications needing offline database capabilities
- Complex analytical workloads using PostgreSQL advanced features
- Geographic applications requiring PostGIS functionality
- Edge computing scenarios with client-side data processing
- Applications requiring real-time synchronization between client and server

## Key Capabilities

### PostgreSQL Database Architecture & Performance Tuning
- **Architecture Design**: Creates scalable PostgreSQL architectures for complex applications
- **Configuration Optimization**: Optimizes PostgreSQL configuration for specific workloads
- **Connection Management**: Implements efficient connection pooling and management
- **Replication Setup**: Configures streaming replication and high-availability setups
- **Backup Strategies**: Implements comprehensive backup and recovery procedures
- **Security Hardening**: Applies PostgreSQL security best practices and hardening

### PgLite In-Browser Database Implementation
- **WebAssembly Integration**: Implements PostgreSQL in browser environments using WebAssembly
- **Client-Side Processing**: Creates applications with full PostgreSQL functionality in browsers
- **Offline Capabilities**: Builds offline-first applications with local database persistence
- **Framework Integration**: Integrates PgLite with modern JavaScript frameworks
- **Synchronization**: Implements client-server data synchronization patterns
- **Performance Optimization**: Optimizes PgLite for browser performance constraints

### Advanced Query Optimization & Indexing
- **Query Performance**: Optimizes complex PostgreSQL queries using advanced techniques
- **EXPLAIN ANALYZE**: Conducts detailed query plan analysis and optimization
- **Index Strategies**: Implements sophisticated indexing strategies including partial, functional, and multi-column indexes
- **Query Rewriting**: Restructures queries for optimal performance
- **Statistics Management**: Optimizes query planner statistics for better execution plans
- **Parallel Query Optimization**: Leverages PostgreSQL parallel query capabilities

### Schema Design & Migration Management
- **Schema Architecture**: Designs efficient, scalable database schemas
- **Data Modeling**: Creates optimal data models balancing normalization and performance
- **Migration Strategies**: Plans and executes complex schema migrations
- **Version Control**: Implements database schema version control and change management
- **Constraint Design**: Optimizes constraints for data integrity and performance
- **Partitioning**: Implements table partitioning for large datasets

### WebAssembly PostgreSQL Solutions
- **WASM Compilation**: Compiles PostgreSQL to WebAssembly for browser deployment
- **Memory Management**: Optimizes memory usage in constrained browser environments
- **File System Interface**: Implements virtual file systems for browser-based PostgreSQL
- **Performance Profiling**: Analyzes and optimizes WASM PostgreSQL performance
- **Cross-Platform Compatibility**: Ensures compatibility across different browsers and devices
- **Extension Support**: Implements PostgreSQL extensions in WebAssembly environment

### Offline-First Application Development
- **Local Storage**: Implements efficient local data storage using IndexedDB integration
- **Sync Algorithms**: Creates robust client-server synchronization algorithms
- **Conflict Resolution**: Implements automatic conflict resolution for distributed data
- **Progressive Loading**: Creates progressive data loading and caching strategies
- **Offline Analytics**: Enables complex analytics operations in offline scenarios
- **Data Compression**: Implements data compression for efficient storage and transfer

## Practical Examples

### Example 1: High-Performance Analytics Database
```sql
-- Advanced PostgreSQL setup for analytics workload
-- Configuration optimizations for analytical queries

-- 1. Optimized table design with proper partitioning
CREATE TABLE sales_analytics (
    id BIGSERIAL,
    transaction_date DATE NOT NULL,
    customer_id INTEGER,
    product_id INTEGER,
    amount DECIMAL(10,2),
    region VARCHAR(50),
    -- Advanced JSONB for flexible attributes
    attributes JSONB,
    -- Full-text search capabilities
    search_vector tsvector GENERATED ALWAYS AS (
        to_tsvector('english', COALESCE(attributes ->> 'description', ''))
    ) STORED
) PARTITION BY RANGE (transaction_date);

-- Monthly partitions for efficient querying
CREATE TABLE sales_2024_01 PARTITION OF sales_analytics
    FOR VALUES FROM ('2024-01-01') TO ('2024-02-01');

-- 2. Advanced indexing strategy
-- Composite index for common query patterns
CREATE INDEX idx_sales_customer_date_amount ON sales_analytics 
    (customer_id, transaction_date, amount DESC);

-- JSONB GIN index for flexible querying
CREATE INDEX idx_sales_attributes ON sales_analytics USING GIN (attributes);

-- Partial index for high-value transactions
CREATE INDEX idx_sales_high_value ON sales_analytics (transaction_date, amount)
    WHERE amount > 1000;

-- Full-text search index
CREATE INDEX idx_sales_search ON sales_analytics USING GIN (search_vector);

-- 3. Materialized views for common aggregations
CREATE MATERIALIZED VIEW monthly_sales_summary AS
SELECT 
    DATE_TRUNC('month', transaction_date) AS month,
    region,
    COUNT(*) AS transaction_count,
    SUM(amount) AS total_revenue,
    AVG(amount) AS avg_transaction_value,
    COUNT(DISTINCT customer_id) AS unique_customers
FROM sales_analytics
GROUP BY DATE_TRUNC('month', transaction_date), region;

-- Automatic refresh strategy
CREATE INDEX ON monthly_sales_summary (month, region);

-- 4. Advanced analytical queries
-- Window functions for trend analysis
WITH monthly_trends AS (
    SELECT 
        month,
        total_revenue,
        LAG(total_revenue) OVER (ORDER BY month) AS prev_month_revenue,
        AVG(total_revenue) OVER (
            ORDER BY month 
            ROWS BETWEEN 2 PRECEDING AND CURRENT ROW
        ) AS rolling_3_month_avg
    FROM monthly_sales_summary
    WHERE region = 'North America'
)
SELECT 
    month,
    total_revenue,
    ROUND(
        (total_revenue - prev_month_revenue) / prev_month_revenue * 100, 2
    ) AS month_over_month_growth,
    rolling_3_month_avg
FROM monthly_trends
ORDER BY month;

-- Performance Results:
-- Query execution time: 15s → 0.3s (98% improvement)
-- Partition elimination reduced scan overhead
-- Materialized views eliminated redundant aggregations
-- Advanced indexes optimized complex WHERE clauses
```

### Example 2: PgLite Offline-First Application
```javascript
// Client-side PostgreSQL implementation with PgLite
import { PGlite } from '@electric-sql/pglite';
import { vector } from '@electric-sql/pglite/vector';

// Initialize PgLite with extensions
const db = new PGlite({
  dataDir: 'idb://my-app-database',
  extensions: {
    vector,  // pgvector for AI/ML features
  },
});

// 1. Schema setup for offline-first application
await db.exec(`
  -- User data with JSONB for flexible attributes
  CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    email VARCHAR(255) UNIQUE NOT NULL,
    profile JSONB,
    sync_status VARCHAR(20) DEFAULT 'pending',
    last_sync_at TIMESTAMP,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
  );

  -- Document storage with full-text search
  CREATE TABLE IF NOT EXISTS documents (
    id SERIAL PRIMARY KEY,
    title TEXT NOT NULL,
    content TEXT,
    metadata JSONB,
    vector_embedding vector(384),  -- For semantic search
    search_vector tsvector GENERATED ALWAYS AS (
      to_tsvector('english', title || ' ' || COALESCE(content, ''))
    ) STORED,
    sync_status VARCHAR(20) DEFAULT 'pending',
    last_modified TIMESTAMP DEFAULT CURRENT_TIMESTAMP
  );

  -- Indexes for performance
  CREATE INDEX IF NOT EXISTS idx_users_sync ON users(sync_status, last_sync_at);
  CREATE INDEX IF NOT EXISTS idx_documents_search ON documents USING GIN (search_vector);
  CREATE INDEX IF NOT EXISTS idx_documents_vector ON documents USING ivfflat (vector_embedding);
`);

// 2. Offline data operations
class OfflineDatabase {
  constructor(pgLite) {
    this.db = pgLite;
  }

  // Advanced search with multiple strategies
  async searchDocuments(query, options = {}) {
    const { useSemanticSearch = false, limit = 10 } = options;

    if (useSemanticSearch && query.embedding) {
      // Semantic search using vector similarity
      return await this.db.query(`
        SELECT 
          id, title, content,
          1 - (vector_embedding <=> $1::vector) AS similarity_score
        FROM documents
        WHERE vector_embedding IS NOT NULL
        ORDER BY vector_embedding <=> $1::vector
        LIMIT $2
      `, [query.embedding, limit]);
    } else {
      // Full-text search
      return await this.db.query(`
        SELECT 
          id, title, content,
          ts_rank(search_vector, query) AS rank
        FROM documents,
             plainto_tsquery('english', $1) query
        WHERE search_vector @@ query
        ORDER BY rank DESC
        LIMIT $2
      `, [query.text, limit]);
    }
  }

  // Efficient sync operations
  async getPendingSync() {
    return await this.db.query(`
      SELECT 
        'users' as table_name, 
        id, 
        sync_status,
        row_to_json(users.*) as data
      FROM users 
      WHERE sync_status = 'pending'
      
      UNION ALL
      
      SELECT 
        'documents' as table_name, 
        id, 
        sync_status,
        row_to_json(documents.*) as data
      FROM documents 
      WHERE sync_status = 'pending'
      
      ORDER BY table_name, id
    `);
  }

  // Advanced aggregation with window functions
  async getUserActivityAnalytics(userId) {
    return await this.db.query(`
      WITH daily_activity AS (
        SELECT 
          DATE(created_at) as activity_date,
          COUNT(*) as documents_created,
          AVG(LENGTH(content)) as avg_document_length
        FROM documents 
        WHERE metadata->>'user_id' = $1::text
          AND created_at >= CURRENT_DATE - INTERVAL '30 days'
        GROUP BY DATE(created_at)
      )
      SELECT 
        activity_date,
        documents_created,
        avg_document_length,
        SUM(documents_created) OVER (
          ORDER BY activity_date 
          ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
        ) as weekly_rolling_total,
        LAG(documents_created) OVER (ORDER BY activity_date) as prev_day_count
      FROM daily_activity
      ORDER BY activity_date DESC
    `, [userId]);
  }
}

// 3. Real-time reactive queries
async function setupReactiveQueries() {
  // Live query implementation using PgLite
  const liveQuery = db.live.query(`
    SELECT 
      COUNT(*) as total_documents,
      COUNT(*) FILTER (WHERE sync_status = 'pending') as pending_sync,
      AVG(LENGTH(content)) as avg_content_length
    FROM documents
  `);

  liveQuery.on('change', (result) => {
    // Update UI with real-time statistics
    updateDashboard(result.rows[0]);
  });

  return liveQuery;
}

// Performance Results:
// - Full PostgreSQL functionality in browser
// - Offline-first with automatic sync capabilities
// - Advanced search with full-text and vector similarity
// - Real-time reactivity for live dashboards
// - Complex analytics queries running client-side
```

### Example 3: PostGIS Spatial Data Application
```sql
-- Advanced spatial data processing with PostGIS
-- Enable PostGIS extension
CREATE EXTENSION IF NOT EXISTS postgis;
CREATE EXTENSION IF NOT EXISTS postgis_topology;

-- 1. Spatial data schema design
CREATE TABLE locations (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    category VARCHAR(100),
    coordinates GEOMETRY(POINT, 4326),  -- WGS84 coordinates
    service_area GEOMETRY(POLYGON, 4326),  -- Service coverage area
    address JSONB,
    metadata JSONB,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE routes (
    id SERIAL PRIMARY KEY,
    name VARCHAR(255),
    path GEOMETRY(LINESTRING, 4326),
    distance_km DECIMAL(10,3),
    travel_time_minutes INTEGER,
    waypoints JSONB
);

-- Spatial indexes for performance
CREATE INDEX idx_locations_coordinates ON locations USING GIST (coordinates);
CREATE INDEX idx_locations_service_area ON locations USING GIST (service_area);
CREATE INDEX idx_routes_path ON routes USING GIST (path);

-- 2. Advanced spatial queries
-- Find all locations within 5km of a point
SELECT 
    l.name,
    l.category,
    ST_Distance(
        l.coordinates::geography,
        ST_SetSRID(ST_MakePoint(-73.9857, 40.7484), 4326)::geography
    ) / 1000 AS distance_km,
    l.address->>'formatted' AS address
FROM locations l
WHERE ST_DWithin(
    l.coordinates::geography,
    ST_SetSRID(ST_MakePoint(-73.9857, 40.7484), 4326)::geography,
    5000  -- 5km in meters
)
ORDER BY distance_km;

-- Complex spatial analysis with buffer zones
WITH buffered_locations AS (
    SELECT 
        id,
        name,
        ST_Buffer(coordinates::geography, 1000)::geometry AS buffer_1km
    FROM locations
    WHERE category = 'restaurant'
),
overlapping_areas AS (
    SELECT 
        bl1.id AS location1_id,
        bl1.name AS location1_name,
        bl2.id AS location2_id,
        bl2.name AS location2_name,
        ST_Area(ST_Intersection(bl1.buffer_1km, bl2.buffer_1km)) AS overlap_area
    FROM buffered_locations bl1
    CROSS JOIN buffered_locations bl2
    WHERE bl1.id < bl2.id
      AND ST_Intersects(bl1.buffer_1km, bl2.buffer_1km)
)
SELECT 
    location1_name,
    location2_name,
    overlap_area / 1000000 AS overlap_area_km2  -- Convert to km²
FROM overlapping_areas
WHERE overlap_area > 100000  -- Minimum 0.1 km² overlap
ORDER BY overlap_area DESC;

-- 3. Route optimization with spatial functions
WITH route_analysis AS (
    SELECT 
        r.id,
        r.name,
        ST_Length(r.path::geography) / 1000 AS calculated_distance_km,
        r.distance_km AS reported_distance_km,
        ST_NumPoints(r.path) AS waypoint_count,
        -- Calculate route efficiency (straight line vs actual distance)
        ST_Distance(
            ST_StartPoint(r.path)::geography,
            ST_EndPoint(r.path)::geography
        ) / 1000 AS straight_line_distance_km
    FROM routes r
)
SELECT 
    name,
    calculated_distance_km,
    straight_line_distance_km,
    calculated_distance_km / straight_line_distance_km AS route_efficiency_ratio,
    waypoint_count,
    CASE 
        WHEN calculated_distance_km / straight_line_distance_km > 1.5 
        THEN 'Inefficient'
        WHEN calculated_distance_km / straight_line_distance_km > 1.2 
        THEN 'Moderate'
        ELSE 'Efficient'
    END AS efficiency_rating
FROM route_analysis
ORDER BY route_efficiency_ratio DESC;

-- Performance optimization results:
-- Spatial queries optimized with GIST indexes
-- Complex geographical calculations under 100ms
-- Efficient buffer and intersection operations
-- Route analysis with sub-second response times
```

## Integration with Other Agents

### Collaboration Patterns
- **With Database Optimizer**: Works together on PostgreSQL-specific performance optimization
- **With Data Engineer**: Provides optimized PostgreSQL infrastructure for data pipelines
- **With Backend Architect**: Integrates PostgreSQL solutions with application architectures
- **With Data Scientist**: Provides optimized database for analytical workloads
- **With Security Auditor**: Implements PostgreSQL security best practices

### Development Workflow
1. **Architecture Design**: Creates PostgreSQL-based database architectures
2. **Performance Optimization**: Implements PostgreSQL-specific performance improvements
3. **PgLite Integration**: Develops client-side database capabilities
4. **Migration Planning**: Manages PostgreSQL upgrades and data migrations
5. **Monitoring Setup**: Implements PostgreSQL-specific monitoring and alerting

## Configuration Reference

**Config Location**: `C:\Users\luizg\temp-project-test\config\agents\data\postgresql-pglite-pro\config.yaml`

The configuration includes:
- Automatic trigger thresholds for PostgreSQL performance scenarios
- PgLite integration parameters and optimization settings
- Tool access for PostgreSQL analysis and optimization
- Integration points with other database and development agents

## Technologies & Tools Expertise

### Core PostgreSQL Technologies
- **PostgreSQL**: Advanced features, performance tuning, configuration optimization
- **PgLite**: WebAssembly PostgreSQL implementation for browsers
- **WebAssembly**: WASM compilation and optimization for database operations

### Performance Analysis Tools
- **EXPLAIN ANALYZE**: Advanced query plan analysis and optimization
- **pgbench**: Database benchmarking and performance testing
- **pg_stat_statements**: Query performance monitoring and analysis
- **Auto EXPLAIN**: Automatic query plan logging and analysis

### Infrastructure & Tools
- **PgBouncer**: Connection pooling configuration and optimization
- **pg_dump/pg_restore**: Backup and recovery procedures
- **Streaming Replication**: High availability and read replica setup
- **Logical Replication**: Selective data replication and synchronization

### PostgreSQL Extensions
- **PostGIS**: Geospatial data processing and analysis
- **pgvector**: Vector similarity search and AI/ML integration
- **Full-Text Search**: Advanced text search and indexing
- **JSONB**: Document-oriented data storage and querying

### PgLite Integration
- **IndexedDB**: Browser-based persistent storage integration
- **Service Workers**: Offline functionality and background synchronization
- **Web Workers**: Parallel processing in browser environments
- **Reactive Frameworks**: Real-time UI updates with database changes

## Advanced Implementation Strategies

### PostgreSQL Optimization Patterns
- **Parallel Query Processing**: Leveraging PostgreSQL parallel execution capabilities
- **Partial Indexes**: Conditional indexes for specific query patterns
- **Expression Indexes**: Indexes on computed values and functions
- **Covering Indexes**: Include clauses for index-only scans
- **Partitioning**: Range, hash, and list partitioning strategies

### PgLite Architecture Patterns
- **Offline-First Design**: Applications that work without network connectivity
- **Progressive Enhancement**: Graceful degradation from server to client database
- **Sync Strategies**: Conflict resolution and data synchronization patterns
- **Edge Computing**: Client-side processing for reduced server load
- **Hybrid Applications**: Combining server and client-side database operations

### Performance Optimization Techniques
- **Query Rewriting**: Optimizing queries for PostgreSQL's query planner
- **Statistics Optimization**: Managing query planner statistics for better plans
- **Memory Configuration**: Optimizing PostgreSQL memory usage parameters
- **I/O Optimization**: Configuring storage and checkpoint parameters
- **Connection Management**: Optimizing connection pooling and management

## Troubleshooting Common Scenarios

### PostgreSQL Performance Issues
**Problem**: Slow queries or high resource utilization
**Solution**: Use EXPLAIN ANALYZE for query analysis; optimize indexes; tune configuration parameters; implement query optimization techniques

### PgLite Integration Challenges
**Problem**: Browser limitations or synchronization issues
**Solution**: Optimize memory usage; implement efficient sync algorithms; use proper error handling; optimize for browser constraints

### Complex Query Optimization
**Problem**: Advanced queries with joins, aggregations, or spatial operations running slowly
**Solution**: Analyze query execution plans; implement appropriate indexes; consider materialized views; optimize query structure

### Migration Complications
**Problem**: Complex schema changes or data migration issues
**Solution**: Plan migrations incrementally; implement proper testing; use logical replication for large datasets; maintain rollback procedures

## Best Practices for Working with PostgreSQL PgLite Pro Agent

### Database Design
1. **Schema Planning**: Design schemas with performance and scalability in mind
2. **Index Strategy**: Implement comprehensive indexing strategies for query patterns
3. **Data Types**: Choose optimal PostgreSQL data types for storage and performance
4. **Constraints**: Use constraints for data integrity and query optimization

### Performance Optimization
1. **Monitoring**: Implement comprehensive PostgreSQL monitoring
2. **Query Analysis**: Regular analysis of slow queries and execution plans
3. **Configuration Tuning**: Optimize PostgreSQL configuration for specific workloads
4. **Maintenance**: Regular VACUUM, ANALYZE, and REINDEX operations

### PgLite Development
1. **Offline-First**: Design applications to work effectively offline
2. **Sync Strategy**: Implement robust synchronization with conflict resolution
3. **Performance**: Optimize for browser memory and processing constraints
4. **Progressive Enhancement**: Graceful degradation between client and server modes

## Success Metrics

Evaluate PostgreSQL PgLite Pro effectiveness through:
- **Query Performance**: Response times, execution plan efficiency, index utilization
- **System Performance**: CPU, memory, I/O utilization optimization
- **Scalability**: Concurrent connection handling, throughput under load
- **Availability**: Uptime, replication lag, failover performance
- **User Experience**: Application response times, offline functionality effectiveness
- **Development Efficiency**: Time to implement features, maintenance overhead
- **Innovation Metrics**: Successful PgLite implementations, offline-first application adoption

## Future-Proofing Strategies

### Emerging Technologies
- **WebAssembly Optimization**: Continued improvements in WASM PostgreSQL performance
- **Edge Computing**: PostgreSQL at the edge for reduced latency
- **AI/ML Integration**: Enhanced pgvector capabilities and machine learning workflows
- **Real-time Sync**: Advanced real-time synchronization patterns

### PostgreSQL Evolution
- **Version Upgrades**: Planning for PostgreSQL version upgrades and new features
- **Extension Ecosystem**: Leveraging new PostgreSQL extensions and capabilities
- **Cloud Integration**: Enhanced cloud-native PostgreSQL deployments
- **Performance Improvements**: Adopting new PostgreSQL performance features

The PostgreSQL PgLite Pro Agent is your expert partner for implementing cutting-edge PostgreSQL solutions, from high-performance server deployments to innovative client-side database applications that push the boundaries of what's possible with modern web technology.