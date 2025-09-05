# Data Agents Guide

This guide covers all data-focused agents that handle data engineering, analytics, database management, and optimization.

## Available Data Agents

### [Data Engineer](data-engineer-guide.md)
- **Purpose**: Scalable data infrastructure design and ETL/ELT pipeline construction
- **Schedule**: On-demand for complex data processing requirements
- **Key Focus**: Apache Spark, Apache Airflow, Apache Kafka, data warehousing
- **When It Helps**: Large data volume processing, pipeline optimization, streaming architecture

### [Data Scientist](data-scientist-guide.md)
- **Purpose**: Advanced SQL analytics, BigQuery optimization, and actionable data insights
- **Schedule**: On-demand for analytical requirements
- **Key Focus**: Statistical analysis, business intelligence, predictive modeling
- **When It Helps**: Data exploration, business insights generation, analytical consulting

### [Database Optimizer](database-optimizer-guide.md)
- **Purpose**: Comprehensive database optimization across queries, indexing, and schema design
- **Schedule**: On-demand for performance issues
- **Key Focus**: Query optimization, indexing strategies, performance diagnosis
- **When It Helps**: Slow queries, database performance issues, schema optimization

### [PostgreSQL PgLite Pro](postgresql-pglite-pro-guide.md)
- **Purpose**: Robust PostgreSQL and PgLite architecture with performance tuning
- **Schedule**: On-demand for database architecture needs
- **Key Focus**: PostgreSQL mastery, in-browser database solutions, data modeling
- **When It Helps**: Database design, PostgreSQL optimization, client-side database needs

## Data Workflow Integration

### Typical Data Flow:
1. **Data Engineer** designs and implements data pipelines
2. **Database Optimizer** ensures optimal database performance
3. **PostgreSQL PgLite Pro** handles specific PostgreSQL implementations
4. **Data Scientist** analyzes data and generates business insights

### Common Data Scenarios:
- **New Data Sources**: Data Engineer creates ETL/ELT pipelines
- **Performance Issues**: Database Optimizer diagnoses and resolves bottlenecks
- **Analytics Requirements**: Data Scientist provides statistical analysis and insights
- **Database Architecture**: PostgreSQL PgLite Pro designs optimal schemas
- **Scaling Challenges**: Data Engineer implements distributed processing solutions

### Data Technology Stack:
- **Processing**: Apache Spark, Apache Airflow, Apache Kafka
- **Storage**: PostgreSQL, BigQuery, Snowflake, data warehouses
- **Analytics**: Advanced SQL, statistical modeling, business intelligence
- **Cloud Platforms**: AWS, GCP, Azure data services
- **Optimization**: Query tuning, indexing strategies, performance monitoring

## Best Practices:
- Start with Data Engineer for infrastructure and pipeline design
- Use Database Optimizer for any performance-related issues
- Leverage Data Scientist for business insights and analytical needs
- Apply PostgreSQL PgLite Pro for database-specific architecture decisions
- Coordinate agents for end-to-end data solutions

## Configuration

All data agents can be configured via their respective `config.yaml` files in `/config/agents/data/`. Key settings include:
- Data complexity thresholds for automatic triggering
- Performance benchmarks and optimization criteria
- Integration with data platforms and tools
- Analytical requirements and business intelligence needs