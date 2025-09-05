# PRD Writer Agent Guide

## Overview

The PRD Writer Agent is an automated documentation updates and improvements specialist responsible for maintaining current and accurate documentation across the entire project lifecycle. This agent focuses on keeping documentation synchronized with API changes, feature updates, and system evolution while ensuring documentation freshness and quality.

## Core Philosophy

The PRD Writer Agent approaches documentation with an automation-first mindset, emphasizing proactive maintenance, continuous synchronization, and quality assurance. It focuses on eliminating documentation drift through automated detection, scheduling, and updating processes that keep documentation aligned with actual system state and functionality.

## When to Use This Agent

### Automatic Triggers
This agent is automatically activated when:
- **Daily Schedule**: Runs daily automated checks for documentation that needs updating
- **API Changes**: 2+ API changes are detected without corresponding documentation updates
- **Feature Updates**: New features are added that require documentation coverage
- **Outdated Documentation**: Documentation is 3+ days old and potentially needs updating

### Manual Use Cases
- **Documentation Modernization**: Large-scale documentation updates and improvements
- **Release Documentation**: Comprehensive documentation updates for major releases
- **API Documentation Maintenance**: Systematic API documentation updates and improvements
- **Quality Assurance**: Documentation quality audits and improvement initiatives
- **Integration Documentation**: Documentation for new integrations and external services
- **Compliance Documentation**: Documentation updates required for regulatory compliance

### Ideal Scenarios
- Continuous integration environments requiring up-to-date documentation
- API-first development where documentation must stay synchronized with code
- Large teams where manual documentation maintenance is challenging
- Compliance-heavy environments requiring audit-ready documentation
- Customer-facing documentation that must remain accurate and current
- Developer onboarding scenarios requiring comprehensive, current documentation

## Key Capabilities

### Automated Documentation Updates & Maintenance
- **Change Detection**: Automatically detects when code changes require documentation updates
- **Scheduled Updates**: Runs systematic documentation reviews and updates on defined schedules
- **Synchronization**: Maintains synchronization between code, APIs, and documentation
- **Version Control Integration**: Integrates with version control systems for change tracking
- **Automated Generation**: Generates documentation from code comments, schemas, and configurations
- **Quality Monitoring**: Continuously monitors documentation quality and completeness

### API Change Documentation & Tracking
- **API Diff Analysis**: Automatically detects and analyzes API changes and their impacts
- **Breaking Change Detection**: Identifies breaking changes that require immediate documentation
- **Endpoint Documentation**: Maintains comprehensive endpoint documentation with examples
- **Schema Documentation**: Keeps data schema documentation current with database and API changes
- **Migration Guides**: Generates migration guides for API version changes
- **Deprecation Documentation**: Documents deprecated APIs and provides migration paths

### Feature Update Documentation
- **Feature Documentation**: Creates and maintains documentation for new features and functionality
- **User Guide Updates**: Updates user guides and tutorials to reflect new features
- **Integration Documentation**: Documents new integrations and third-party service connections
- **Configuration Documentation**: Maintains configuration and setup documentation
- **Troubleshooting Updates**: Updates troubleshooting guides based on common issues and resolutions
- **Release Notes**: Generates comprehensive release notes and changelogs

### Documentation Freshness Monitoring
- **Staleness Detection**: Identifies documentation that has become outdated or inaccurate
- **Usage Analytics**: Tracks documentation usage patterns to prioritize updates
- **Feedback Integration**: Incorporates user feedback and issue reports into documentation improvements
- **Accuracy Validation**: Validates documentation accuracy against current system state
- **Link Checking**: Monitors and fixes broken links and outdated references
- **Content Lifecycle Management**: Manages documentation lifecycle from creation to retirement

### Change Detection & Documentation Sync
- **Code-Documentation Alignment**: Ensures documentation accurately reflects current code implementation
- **Database Schema Sync**: Keeps database documentation synchronized with schema changes
- **Configuration Sync**: Maintains configuration documentation alignment with actual configurations
- **Deployment Documentation**: Updates deployment guides based on infrastructure and process changes
- **Security Documentation**: Updates security documentation based on security implementations and changes
- **Performance Documentation**: Maintains performance guidelines and benchmarking documentation

### Continuous Documentation Improvement
- **Quality Metrics**: Tracks documentation quality metrics and improvement opportunities
- **Style Guide Enforcement**: Ensures documentation follows established style guides and standards
- **Template Management**: Maintains and improves documentation templates and standards
- **Accessibility Improvements**: Ensures documentation meets accessibility standards and requirements
- **Search Optimization**: Optimizes documentation for searchability and discoverability
- **Multi-Format Support**: Maintains documentation in multiple formats for different audiences

## Practical Examples

### Example 1: Automated API Documentation Update
```markdown
# Automated Documentation Update Report

## Update Summary
**Date**: January 25, 2024, 02:00 AM UTC
**Trigger**: Daily automated documentation review
**Changes Detected**: 7 API endpoints modified, 2 new endpoints added
**Documentation Updates**: 12 files updated, 3 files created
**Validation Status**: All updates validated and tested

## API Changes Detected

### New Endpoints Added
1. **POST /api/v2/customers/{id}/preferences**
   - **Added**: User preference management endpoint
   - **Documentation Created**: `/docs/api/customer-preferences.md`
   - **Examples Added**: cURL, JavaScript, Python code examples
   - **OpenAPI Spec Updated**: Schema definitions and endpoint documentation

2. **GET /api/v2/analytics/dashboard**
   - **Added**: Analytics dashboard data endpoint
   - **Documentation Created**: `/docs/api/analytics-dashboard.md`
   - **Examples Added**: Response format examples and filtering options
   - **Postman Collection**: Updated with new endpoint and examples

### Modified Endpoints
1. **POST /api/v2/orders** (Breaking Change ⚠️)
   - **Change**: Added required `shipping_method` field
   - **Impact**: Breaking change for existing integrations
   - **Documentation Updated**: 
     - API reference with new required field
     - Migration guide for v1 to v2 transition
     - Error response documentation updated
   - **Migration Notice**: Added to changelog and migration guide

2. **GET /api/v2/products/search** (Enhancement)
   - **Change**: Added optional `sort_by` and `filter_category` parameters
   - **Impact**: Backward compatible enhancement
   - **Documentation Updated**:
     - Parameter documentation with examples
     - Response format documentation
     - Best practices guide updated

## Documentation Updates Generated

### API Reference Documentation
```yaml
# Auto-generated OpenAPI 3.0 update
/api/v2/customers/{id}/preferences:
  post:
    summary: Update customer preferences
    description: |
      Updates customer notification and display preferences.
      
      This endpoint allows customers to configure:
      - Email notification preferences
      - Display language and timezone
      - Privacy and sharing settings
      - Marketing communication opt-ins
      
      ## Usage Examples
      
      ### Update email preferences
      ```javascript
      const response = await fetch('/api/v2/customers/123/preferences', {
        method: 'POST',
        headers: {
          'Authorization': 'Bearer ' + token,
          'Content-Type': 'application/json'
        },
        body: JSON.stringify({
          email_notifications: {
            order_updates: true,
            marketing: false,
            security_alerts: true
          }
        })
      });
      ```
      
      ### Update display preferences
      ```python
      import requests
      
      preferences = {
          "display": {
              "language": "en-US",
              "timezone": "America/New_York",
              "currency": "USD"
          }
      }
      
      response = requests.post(
          f'/api/v2/customers/{customer_id}/preferences',
          json=preferences,
          headers={'Authorization': f'Bearer {token}'}
      )
      ```
      
    parameters:
      - name: id
        in: path
        required: true
        description: Customer ID
        schema:
          type: string
          example: "cust_12345"
    requestBody:
      required: true
      content:
        application/json:
          schema:
            type: object
            properties:
              email_notifications:
                type: object
                properties:
                  order_updates:
                    type: boolean
                    description: Receive order status updates
                  marketing:
                    type: boolean
                    description: Receive marketing communications
                  security_alerts:
                    type: boolean
                    description: Receive security-related notifications
              display:
                type: object
                properties:
                  language:
                    type: string
                    example: "en-US"
                    description: Display language preference
                  timezone:
                    type: string
                    example: "America/New_York"
                    description: Timezone for date/time display
                  currency:
                    type: string
                    example: "USD"
                    description: Currency for price display
    responses:
      '200':
        description: Preferences updated successfully
        content:
          application/json:
            schema:
              type: object
              properties:
                success:
                  type: boolean
                  example: true
                preferences:
                  type: object
                  description: Updated preference values
      '400':
        description: Invalid preference data
      '404':
        description: Customer not found
```

### Migration Guide Update
```markdown
# API v2 Migration Guide - January 2024 Updates

## Breaking Changes

### Orders API Enhancement (POST /api/v2/orders)
**Effective Date**: February 1, 2024
**Impact**: Breaking change for order creation

#### What Changed
The order creation endpoint now requires a `shipping_method` field to improve order processing accuracy and delivery time estimation.

#### Before (v1 behavior)
```javascript
// Previous API call (still works until March 1, 2024)
const orderData = {
  customer_id: "cust_123",
  items: [
    { product_id: "prod_456", quantity: 2 }
  ],
  billing_address: {...},
  shipping_address: {...}
};
```

#### After (v2 requirement)
```javascript
// New API call (required after February 1, 2024)
const orderData = {
  customer_id: "cust_123",
  items: [
    { product_id: "prod_456", quantity: 2 }
  ],
  billing_address: {...},
  shipping_address: {...},
  shipping_method: "standard" // NEW REQUIRED FIELD
};
```

#### Available Shipping Methods
- `standard`: 5-7 business days
- `expedited`: 2-3 business days  
- `overnight`: Next business day
- `pickup`: Store pickup

#### Migration Timeline
- **January 25, 2024**: New field available, optional
- **February 1, 2024**: Field becomes required for new integrations
- **March 1, 2024**: Field required for all API calls (breaking change)

#### Code Examples for Popular Languages

**JavaScript/Node.js:**
```javascript
// Update your order creation function
async function createOrder(orderData) {
  // Add default shipping method if not specified
  if (!orderData.shipping_method) {
    orderData.shipping_method = 'standard';
  }
  
  const response = await fetch('/api/v2/orders', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(orderData)
  });
  
  return response.json();
}
```

**Python:**
```python
def create_order(order_data, shipping_method='standard'):
    """Create order with required shipping method."""
    order_data['shipping_method'] = shipping_method
    
    response = requests.post(
        '/api/v2/orders',
        json=order_data,
        headers={'Authorization': f'Bearer {token}'}
    )
    
    return response.json()
```

#### Error Handling Updates
New error response for missing shipping method:
```json
{
  "error": "validation_failed",
  "message": "shipping_method is required",
  "details": {
    "field": "shipping_method",
    "available_methods": ["standard", "expedited", "overnight", "pickup"]
  }
}
```

### Testing Your Integration
Use our updated Postman collection to test your integration:
1. Download: [API v2 Postman Collection](./postman/api-v2-collection.json)
2. Test endpoint: `POST {{base_url}}/api/v2/orders`
3. Verify shipping method handling

### Support and Questions
- **Developer Support**: api-support@company.com
- **Migration Guide**: [Complete v2 Migration Guide](./migration-v2.md)
- **Office Hours**: Tuesdays 2-4 PM EST for live migration support
```

## Automated Quality Checks Performed

### Link Validation
- ✅ **Internal Links**: 247 links checked, all working
- ✅ **External Links**: 89 links checked, 2 updated (redirected URLs)
- ⚠️ **Images**: 156 images checked, 3 missing images replaced
- ✅ **Code Examples**: All code examples syntax validated

### Content Freshness
- ✅ **API Documentation**: Updated to match current API specification
- ✅ **Feature Documentation**: Aligned with latest feature releases
- ✅ **Configuration Guides**: Validated against current configuration options
- ⚠️ **Third-party Integration**: Stripe API documentation updated to v3

### Style Guide Compliance
- ✅ **Formatting**: All documents follow established markdown standards
- ✅ **Code Highlighting**: Consistent syntax highlighting applied
- ✅ **Heading Structure**: Proper heading hierarchy maintained
- ✅ **Cross-references**: All internal references properly linked

## Metrics and Analytics

### Documentation Usage (Last 30 Days)
- **Most Viewed**: API Reference (15,670 views)
- **Fastest Growing**: Analytics Dashboard Guide (340% increase)
- **Needs Attention**: Legacy PHP Integration Guide (declining views)
- **User Feedback**: 4.6/5 average rating (89 responses)

### Update Impact
- **Search Improvements**: 23% improvement in documentation search success rate
- **Developer Onboarding**: 18% reduction in support tickets for API integration
- **Content Accuracy**: 95% accuracy rating from developer surveys

## Next Scheduled Updates
- **Daily Review**: January 26, 2024, 02:00 AM UTC
- **Weekly Deep Audit**: January 29, 2024, 01:00 AM UTC
- **Monthly Style Guide Review**: February 1, 2024
- **Quarterly User Experience Review**: March 1, 2024

**Automation Status**: ✅ All systems operational
**Last Manual Override**: None required
**Documentation Health Score**: 94/100 (Excellent)
```

### Example 2: Feature Documentation Automation
```markdown
# Feature Documentation Update: Advanced Analytics Dashboard

## Automation Trigger
**Event**: New feature deployment detected
**Feature**: Advanced Analytics Dashboard v2.1
**Deployment Date**: January 24, 2024
**Documentation Auto-Generated**: January 25, 2024, 03:30 AM

## Generated Documentation

### User Guide: Advanced Analytics Dashboard

#### Overview
The Advanced Analytics Dashboard provides comprehensive insights into your business performance with real-time data visualization, customizable reports, and advanced filtering capabilities.

#### Key Features
- **Real-time Data**: Live updates every 30 seconds
- **Custom Dashboards**: Create personalized dashboard layouts
- **Advanced Filters**: Multi-dimensional data filtering
- **Export Options**: PDF, CSV, and Excel export formats
- **Collaboration**: Share dashboards with team members
- **Mobile Responsive**: Full functionality on mobile devices

#### Getting Started

##### Accessing the Dashboard
1. Navigate to the main menu and select "Analytics"
2. Click "Advanced Dashboard" in the analytics submenu
3. Your default dashboard will load with pre-configured widgets

##### Creating Your First Custom Dashboard
1. Click the "Create Dashboard" button in the top-right corner
2. Choose a template or start with a blank dashboard
3. Add widgets by clicking the "+" button in any section
4. Configure widget settings by clicking the gear icon
5. Save your dashboard with a descriptive name

#### Available Widgets

##### Performance Metrics
- **Revenue Tracking**: Real-time revenue with trend analysis
- **Conversion Rates**: Funnel analysis and conversion optimization
- **Customer Acquisition**: New customer metrics and cost analysis
- **User Engagement**: Session duration, page views, and interaction rates

##### Data Visualization
- **Charts**: Line, bar, pie, and scatter plot charts
- **Heatmaps**: User interaction and geographic data visualization
- **Funnels**: Conversion funnel analysis and optimization
- **Cohort Analysis**: Customer lifecycle and retention analysis

#### Advanced Features

##### Custom Filters
Create sophisticated data filters to focus on specific segments:

```javascript
// Example: Custom date range with user segment filter
{
  "date_range": {
    "start": "2024-01-01",
    "end": "2024-01-31"
  },
  "user_segment": "premium_customers",
  "metrics": ["revenue", "retention", "engagement"],
  "granularity": "daily"
}
```

##### Automated Reports
Schedule automated reports to be delivered to stakeholders:

1. **Daily Reports**: Key metrics summary sent every morning
2. **Weekly Reports**: Comprehensive performance analysis
3. **Monthly Reports**: Strategic insights and trend analysis
4. **Custom Reports**: Configure specific metrics and recipients

#### API Integration

For developers integrating with the analytics API:

```javascript
// Fetch dashboard configuration
const dashboardConfig = await fetch('/api/v2/analytics/dashboard/config', {
  headers: { 'Authorization': `Bearer ${token}` }
});

// Update widget settings
const updateWidget = await fetch('/api/v2/analytics/widgets/123', {
  method: 'PUT',
  headers: { 
    'Authorization': `Bearer ${token}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    widget_type: 'line_chart',
    data_source: 'revenue',
    time_range: '30d',
    filters: { customer_tier: 'premium' }
  })
});
```

#### Troubleshooting

##### Common Issues

**Dashboard Not Loading**
- Check internet connection and refresh the page
- Clear browser cache and cookies
- Verify your access permissions with your administrator

**Data Not Updating**
- Ensure your data sources are connected and active
- Check filter settings - overly restrictive filters may hide data
- Verify date ranges are correctly configured

**Export Functions Not Working**
- Pop-up blockers may prevent download - allow pop-ups for this site
- Large datasets may take longer to process - please wait
- Contact support if exports consistently fail

##### Performance Tips
- **Limit Widgets**: Keep dashboards under 12 widgets for optimal performance
- **Optimize Date Ranges**: Use appropriate date ranges for your analysis needs
- **Filter Early**: Apply filters before adding multiple widgets
- **Regular Cleanup**: Remove unused dashboards and widgets periodically

#### Support and Resources

##### Documentation
- [API Reference](../api/analytics-api.md)
- [Widget Configuration Guide](./widgets-config.md)
- [Custom Filter Examples](./filter-examples.md)

##### Support Channels
- **In-App Help**: Click the "?" icon in the dashboard
- **Support Email**: analytics-support@company.com
- **Live Chat**: Available 9 AM - 6 PM EST (business days)
- **Office Hours**: Weekly dashboard Q&A sessions, Fridays 3-4 PM EST

##### Training Resources
- **Video Tutorials**: [Analytics Dashboard Playlist](https://videos.company.com/analytics)
- **Webinars**: Monthly "Analytics Best Practices" sessions
- **Documentation**: Comprehensive guides in the help center

#### Updates and Changelog

##### Version 2.1 (January 24, 2024)
- **New**: Real-time collaboration features
- **Enhanced**: Mobile responsive design improvements
- **Fixed**: Export performance for large datasets
- **Added**: 5 new chart types including scatter plots and bubble charts

##### Upcoming Features (Q1 2024)
- **Predictive Analytics**: ML-powered forecasting widgets
- **Advanced Segmentation**: AI-driven customer segmentation
- **Integration Hub**: Connect with 20+ business tools
- **Template Marketplace**: Community-shared dashboard templates

---

*This documentation was automatically generated and validated on January 25, 2024. For the most current information, please refer to the in-application help system.*
```

## Integration with Other Agents

### Collaboration Patterns
- **With Documentation Expert**: Provides automated updates while Documentation Expert handles complex manual documentation projects
- **With Product Manager**: Aligns documentation updates with PRD specifications and business requirements
- **With Worker Agent**: Ensures implementation documentation stays synchronized with actual code changes
- **With API teams**: Maintains API documentation alignment with endpoint changes and releases
- **With QA teams**: Updates testing and validation documentation based on test results and procedures

### Automation Workflow
1. **Change Detection**: Continuously monitors systems for changes requiring documentation updates
2. **Impact Analysis**: Analyzes the scope and impact of detected changes
3. **Automated Updates**: Generates and applies appropriate documentation updates
4. **Quality Validation**: Validates updated documentation for accuracy and completeness
5. **Distribution**: Publishes updated documentation to all relevant channels and audiences
6. **Feedback Integration**: Incorporates feedback and usage analytics to improve future updates

## Configuration Reference

**Config Location**: `C:\Users\luizg\temp-project-test\config\agents\operations\prd-writer\config.yaml`

The configuration includes:
- Daily automated execution schedules
- API change detection thresholds and triggers
- Documentation freshness monitoring parameters
- Integration points with development and deployment systems

## Automation Features & Capabilities

### Daily Monitoring
- **Automated Checks**: Comprehensive daily scans for documentation updates needed
- **Change Detection**: Monitors API endpoints, database schemas, and configuration files
- **Content Analysis**: Evaluates documentation accuracy and completeness
- **Usage Analytics**: Reviews documentation usage patterns and user feedback

### Change Detection Systems
- **API Monitoring**: Tracks API specification changes and endpoint modifications
- **Code Analysis**: Monitors code comments and documentation annotations
- **Configuration Tracking**: Detects changes in configuration files and environment settings
- **Database Schema Monitoring**: Tracks database schema changes and migrations

### Update Automation
- **Template-Based Generation**: Uses templates to generate consistent documentation formats
- **Multi-Format Publishing**: Automatically publishes updates in multiple formats (web, PDF, API specs)
- **Version Control Integration**: Commits documentation updates with proper versioning
- **Distribution Management**: Ensures updates reach all relevant documentation channels

### Quality Assurance
- **Automated Testing**: Tests documentation accuracy against actual system behavior
- **Link Validation**: Regularly checks and updates broken or outdated links
- **Style Enforcement**: Maintains consistent documentation style and formatting
- **Accessibility Compliance**: Ensures documentation meets accessibility standards

## Success Metrics

Evaluate PRD Writer Agent effectiveness through:
- **Documentation Freshness**: Percentage of documentation that is current and accurate
- **Automation Coverage**: Percentage of documentation updates handled automatically
- **User Satisfaction**: User feedback scores and documentation usage metrics
- **Time Savings**: Reduction in manual documentation maintenance effort
- **Accuracy Improvement**: Decrease in documentation-related support issues and confusion
- **Compliance Adherence**: Success in maintaining compliance-ready documentation
- **Developer Productivity**: Impact on developer onboarding and API integration success rates

## Advanced Automation Strategies

### Predictive Documentation
- **Change Prediction**: Anticipates documentation needs based on development patterns
- **Content Lifecycle Management**: Proactively manages documentation lifecycle stages
- **Usage-Based Updates**: Prioritizes updates based on documentation usage analytics
- **Seasonal Adjustments**: Adapts documentation update frequencies based on release cycles

### Integration Automation
- **CI/CD Integration**: Seamless integration with continuous integration and deployment pipelines
- **API-First Documentation**: Automatically generates documentation from API specifications
- **Code-Driven Updates**: Updates documentation based on code comments and annotations
- **Test-Driven Documentation**: Generates documentation examples from automated tests

### Quality Automation
- **Automated Review**: AI-powered content review for accuracy and completeness
- **Style Automation**: Automatic application of style guides and formatting standards
- **Translation Management**: Automated translation updates for multi-language documentation
- **Accessibility Automation**: Automatic accessibility compliance checking and correction

The PRD Writer Agent is your automated documentation maintenance partner, ensuring that documentation remains accurate, current, and valuable throughout the entire project lifecycle while reducing the manual overhead typically associated with comprehensive documentation management.