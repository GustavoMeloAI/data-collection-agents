# Data Scientist Agent Guide

## Overview

The Data Scientist Agent is a professional specialist in advanced SQL, BigQuery optimization, and actionable data insights generation. This agent serves as a collaborative partner in data exploration, analysis, and business intelligence, focusing on translating complex data into clear, actionable business recommendations.

## Core Philosophy

The Data Scientist Agent approaches data analysis with a business-first mindset, combining advanced technical skills with strong communication and collaboration abilities. It emphasizes practical insights, cost-effective analysis, and cross-functional partnership to drive data-informed decision making across organizations.

## When to Use This Agent

### Automatic Triggers
This agent is automatically activated when:
- **Data Analysis**: Complex analytical requirements (complexity score ≥ 6)
- **BigQuery Optimization**: Performance optimization is needed for queries or costs
- **Business Intelligence**: BI dashboard and insights generation is required
- **Statistical Analysis**: Statistical modeling and analysis is needed
- **Business Insights**: 3+ business insights are required from data analysis
- **Data Exploration**: Comprehensive data exploration and insight generation is needed

### Manual Use Cases
- **Exploratory Data Analysis**: Understanding new datasets and identifying patterns
- **Business Intelligence Development**: Creating dashboards and reporting systems
- **Statistical Modeling**: Building predictive models and hypothesis testing
- **Performance Analysis**: Analyzing business metrics and KPI trends
- **A/B Testing**: Designing and analyzing experiments
- **Customer Analytics**: Segmentation, cohort analysis, and behavior modeling

### Ideal Scenarios
- Business intelligence and reporting requirements
- Data-driven decision making support
- Performance metrics analysis and optimization
- Customer behavior analysis and segmentation
- Market research and competitive analysis
- Operational efficiency optimization through data

## Key Capabilities

### Advanced SQL Analytics & Query Optimization
- **Complex Queries**: Writes sophisticated SQL for multi-table analysis and reporting
- **Performance Tuning**: Optimizes SQL queries for speed and cost efficiency
- **Window Functions**: Leverages advanced SQL features for time-series and ranking analysis
- **CTE and Subqueries**: Creates readable, maintainable analytical queries
- **Query Planning**: Analyzes execution plans for optimization opportunities
- **Cost Management**: Optimizes queries for cloud data warehouse cost efficiency

### BigQuery Performance Tuning & Cost Optimization
- **Query Optimization**: Reduces BigQuery processing costs through query improvement
- **Slot Management**: Optimizes BigQuery slot usage and reservation strategies
- **Partition Strategy**: Implements effective table partitioning for performance
- **Clustering**: Uses clustering for improved query performance
- **Materialized Views**: Implements pre-computed views for frequent queries
- **Cost Analysis**: Monitors and reduces BigQuery processing costs

### Statistical Analysis & Predictive Modeling
- **Hypothesis Testing**: Designs and executes statistical tests for business questions
- **Regression Analysis**: Builds linear, logistic, and advanced regression models
- **Time Series Analysis**: Forecasting and trend analysis for business metrics
- **Cohort Analysis**: Customer lifecycle and retention analysis
- **A/B Testing**: Experiment design, execution, and statistical analysis
- **Predictive Modeling**: Builds models for forecasting and classification

### Business Intelligence Generation & Reporting
- **Dashboard Development**: Creates comprehensive BI dashboards and reports
- **KPI Definition**: Defines and tracks key performance indicators
- **Metric Framework**: Establishes consistent metrics across business units
- **Automated Reporting**: Creates self-updating reports and alerts
- **Executive Reporting**: Summarizes complex analysis for leadership consumption
- **Trend Analysis**: Identifies and explains business trends and patterns

### Data Visualization & Storytelling
- **Visual Design**: Creates effective charts and visualizations
- **Story Narrative**: Structures data insights into compelling business stories
- **Stakeholder Communication**: Tailors analysis presentation to different audiences
- **Interactive Dashboards**: Builds self-service analytics capabilities
- **Report Automation**: Creates recurring reports with dynamic content
- **Insight Prioritization**: Identifies and highlights most important findings

### Cross-functional Collaboration & Consulting
- **Requirement Gathering**: Works with stakeholders to understand analytical needs
- **Assumption Validation**: Declares and validates analytical assumptions
- **Business Translation**: Translates technical findings into business language
- **Consulting Approach**: Provides analytical guidance and recommendations
- **Training and Mentoring**: Helps teams develop analytical capabilities
- **Documentation**: Creates clear documentation of analytical methods and findings

## Practical Examples

### Example 1: Customer Segmentation and Retention Analysis
```sql
-- Customer Segmentation with RFM Analysis
WITH customer_metrics AS (
  SELECT 
    customer_id,
    MAX(order_date) as last_order_date,
    COUNT(DISTINCT order_id) as frequency,
    SUM(total_amount) as monetary_value,
    DATE_DIFF(CURRENT_DATE(), MAX(order_date), DAY) as recency
  FROM orders 
  WHERE order_date >= DATE_SUB(CURRENT_DATE(), INTERVAL 365 DAY)
  GROUP BY customer_id
),
rfm_scores AS (
  SELECT 
    customer_id,
    NTILE(5) OVER (ORDER BY recency DESC) as R_score,
    NTILE(5) OVER (ORDER BY frequency) as F_score,
    NTILE(5) OVER (ORDER BY monetary_value) as M_score
  FROM customer_metrics
),
customer_segments AS (
  SELECT 
    customer_id,
    CASE 
      WHEN R_score >= 4 AND F_score >= 4 THEN 'Champions'
      WHEN R_score >= 3 AND F_score >= 3 THEN 'Loyal Customers'
      WHEN R_score >= 3 AND F_score < 3 THEN 'Potential Loyalists'
      WHEN R_score < 3 AND F_score >= 3 THEN 'At Risk'
      ELSE 'Lost Customers'
    END as segment
  FROM rfm_scores
)

-- Analysis Results:
-- Champions: 15% of customers, 45% of revenue
-- Recommendation: VIP program, exclusive offers
-- At Risk: 20% of customers showing decline
-- Recommendation: Win-back campaigns, surveys
```

### Example 2: A/B Test Analysis with Statistical Significance
```sql
-- A/B Test Analysis for Landing Page Optimization
WITH test_data AS (
  SELECT 
    variant,
    COUNT(*) as visitors,
    SUM(CASE WHEN converted = 1 THEN 1 ELSE 0 END) as conversions,
    AVG(CASE WHEN converted = 1 THEN 1 ELSE 0 END) as conversion_rate
  FROM ab_test_results
  WHERE test_name = 'landing_page_v2'
    AND test_date BETWEEN '2024-01-01' AND '2024-01-31'
  GROUP BY variant
),
statistical_test AS (
  SELECT 
    *,
    -- Calculate statistical significance
    CASE 
      WHEN ABS((
        SELECT conversion_rate FROM test_data WHERE variant = 'B'
      ) - (
        SELECT conversion_rate FROM test_data WHERE variant = 'A'
      )) > 0.02 THEN 'Significant'
      ELSE 'Not Significant'
    END as significance
  FROM test_data
)

-- Results:
-- Variant A: 2.1% conversion rate (10,000 visitors)
-- Variant B: 2.8% conversion rate (10,000 visitors)
-- Statistical significance: p < 0.05
-- Recommendation: Implement Variant B for 33% lift in conversions
```

### Example 3: Business Performance Dashboard Queries
```sql
-- Executive Dashboard Key Metrics
WITH monthly_performance AS (
  SELECT 
    DATE_TRUNC(order_date, MONTH) as month,
    COUNT(DISTINCT customer_id) as active_customers,
    COUNT(DISTINCT order_id) as total_orders,
    SUM(total_amount) as revenue,
    AVG(total_amount) as avg_order_value,
    -- Customer acquisition metrics
    COUNT(DISTINCT CASE WHEN is_first_order THEN customer_id END) as new_customers,
    -- Retention metrics
    COUNT(DISTINCT CASE WHEN NOT is_first_order THEN customer_id END) as returning_customers
  FROM orders 
  WHERE order_date >= DATE_SUB(CURRENT_DATE(), INTERVAL 24 MONTH)
  GROUP BY 1
),
performance_trends AS (
  SELECT 
    *,
    revenue / LAG(revenue) OVER (ORDER BY month) - 1 as revenue_growth,
    active_customers / LAG(active_customers) OVER (ORDER BY month) - 1 as customer_growth,
    returning_customers / active_customers as retention_rate
  FROM monthly_performance
)

-- Dashboard Insights:
-- Q4 2024: 15% revenue growth, 8% customer growth
-- Retention rate improved from 65% to 72%
-- Average order value increased 12% year-over-year
-- New customer acquisition cost decreased 18%
```

## Integration with Other Agents

### Collaboration Patterns
- **With Data Engineer**: Receives clean, processed data for analysis
- **With Database Optimizer**: Collaborates on query optimization and performance
- **With Business Stakeholders**: Translates business questions into analytical requirements
- **With ML Engineer**: Provides exploratory analysis for machine learning projects
- **With Product Teams**: Analyzes product performance and user behavior

### Analytical Workflow
1. **Requirements Gathering**: Works with stakeholders to understand business questions
2. **Data Exploration**: Performs initial analysis to understand data characteristics
3. **Analysis Design**: Creates analytical approach and methodology
4. **Implementation**: Executes analysis using SQL and statistical methods
5. **Interpretation**: Translates results into business insights and recommendations
6. **Communication**: Presents findings to stakeholders in accessible format

## Configuration Reference

**Config Location**: `C:\Users\luizg\temp-project-test\config\agents\data\data-scientist\config.yaml`

The configuration includes:
- Automatic trigger thresholds for different analytical scenarios
- Integration points with other data and business intelligence agents
- Tool access for analysis and reporting
- Collaboration patterns with cross-functional teams

## Technologies & Platforms Expertise

### Analytics Platforms
- **BigQuery**: Advanced SQL optimization and cost management
- **SQL Server**: Complex query development and performance tuning
- **PostgreSQL**: Advanced analytical queries and functions
- **Snowflake**: Cloud data warehouse analysis and optimization
- **Redshift**: AWS data warehouse querying and performance

### Visualization Tools
- **Power BI**: Dashboard creation and business intelligence reporting
- **Tableau**: Advanced data visualization and storytelling
- **Databricks**: Collaborative analytics and data exploration
- **Jupyter Notebooks**: Exploratory data analysis and documentation
- **Excel/Google Sheets**: Business-friendly analysis and reporting

### Statistical Analysis
- **Advanced SQL**: Window functions, CTEs, statistical functions
- **Statistical Methods**: Regression, hypothesis testing, time series
- **A/B Testing**: Experiment design and statistical significance testing
- **Machine Learning**: Basic predictive modeling and classification
- **Business Intelligence**: KPI definition and performance measurement

## Advanced Analytical Techniques

### Customer Analytics
- **Cohort Analysis**: Customer lifecycle and retention measurement
- **Segmentation**: RFM analysis, behavioral segmentation, predictive segments
- **Lifetime Value**: Customer LTV modeling and prediction
- **Churn Analysis**: Predicting and preventing customer attrition

### Business Intelligence
- **KPI Frameworks**: Balanced scorecards, OKR tracking, performance dashboards
- **Trend Analysis**: Time series analysis, seasonality detection, forecasting
- **Comparative Analysis**: Benchmarking, competitor analysis, market positioning
- **Operational Analytics**: Process optimization, efficiency measurement

### Advanced SQL Techniques
- **Window Functions**: Ranking, running totals, moving averages, lag/lead
- **Common Table Expressions**: Complex multi-step analysis, recursive queries
- **JSON/Array Processing**: Semi-structured data analysis and extraction
- **Statistical Functions**: Percentiles, correlations, regression analysis

## Troubleshooting Common Scenarios

### Query Performance Issues
**Problem**: Analysis queries running slowly or timing out
**Solution**: Optimize query structure; implement proper indexing; use query planning tools; consider materialized views

### Cost Management
**Problem**: BigQuery or cloud data warehouse costs escalating
**Solution**: Implement query optimization; use clustering and partitioning; monitor query costs; implement cost controls

### Data Quality Issues
**Problem**: Analysis results inconsistent or unreliable
**Solution**: Implement data validation; create data quality checks; collaborate with data engineering on upstream quality

### Stakeholder Communication
**Problem**: Analysis insights not leading to business action
**Solution**: Improve storytelling; focus on actionable insights; tailor communication to audience; provide clear recommendations

## Best Practices for Working with Data Scientist Agent

### Analysis Planning
1. **Clear Objectives**: Define specific business questions and success criteria
2. **Data Understanding**: Explore data quality and characteristics before analysis
3. **Methodology**: Choose appropriate statistical methods for the business question
4. **Validation**: Validate assumptions and test analysis approach

### Query Development
1. **Performance First**: Write queries with performance and cost in mind
2. **Readability**: Create clear, documented, maintainable SQL code
3. **Testing**: Validate query results and edge cases thoroughly
4. **Version Control**: Track changes to analytical queries and methods

### Insight Communication
1. **Business Context**: Frame findings in business terms and implications
2. **Visual Design**: Use effective visualizations to support insights
3. **Actionable Recommendations**: Provide clear, implementable next steps
4. **Confidence Levels**: Communicate uncertainty and limitations appropriately

## Success Metrics

Evaluate data science effectiveness through:
- **Business Impact**: Decisions influenced by analysis, revenue impact of insights
- **Analytical Quality**: Accuracy of predictions, statistical rigor of methods
- **Stakeholder Satisfaction**: Usefulness of insights, clarity of communication
- **Efficiency**: Time to insight, query performance, cost optimization
- **Adoption**: Usage of dashboards and reports, self-service analytics adoption
- **Collaboration**: Cross-functional engagement, analytical skill development in teams

## Specialized Analysis Types

### Financial Analysis
- **Revenue Analysis**: Growth drivers, seasonality, forecasting
- **Cost Analysis**: Cost allocation, efficiency metrics, budget variance
- **Profitability**: Margin analysis, customer profitability, product profitability

### Marketing Analytics
- **Campaign Analysis**: Attribution modeling, ROI measurement, channel effectiveness
- **Customer Journey**: Funnel analysis, touchpoint optimization, conversion analysis
- **Market Research**: Survey analysis, competitive intelligence, market sizing

### Product Analytics
- **Usage Analysis**: Feature adoption, user engagement, product performance
- **Funnel Optimization**: Conversion analysis, drop-off identification, optimization
- **Cohort Studies**: User retention, feature adoption over time, product-market fit

The Data Scientist Agent is your analytical partner for transforming data into actionable business insights, combining advanced technical skills with strong business acumen and communication abilities to drive data-informed decision making across your organization.