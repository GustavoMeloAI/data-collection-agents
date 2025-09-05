# Nespresso AAA Platform - Data Import System

## Overview

A comprehensive data import system designed to import historical Excel data from the Nespresso AAA farm assessment program into the dual-season PostgreSQL database. The system supports importing data for both historical season (2024/2025) and current season (2025/2026).

## System Architecture

### 1. Database Schema (`database/migrations/001_create_nespresso_schema.sql`)
- **farms_master**: Centralized farm information
- **farm_assessments_2425**: Historical season data (Safra 2024/2025)  
- **farm_assessments_2526**: Current season data (Safra 2025/2026)
- **import_sessions**: Import tracking and progress
- **import_errors**: Detailed error logging

### 2. TypeScript Library (`src/lib/data-import/`)

#### Core Components:
- **types.ts**: TypeScript interfaces and Zod validation schemas
- **column-mapping.ts**: Excel column to database field mapping with Portuguese support
- **excel-processor.ts**: Excel file reading and data transformation using ExcelJS
- **database.ts**: Database operations and import session management
- **import-service.ts**: Main orchestration service
- **index.ts**: Module exports

#### Key Features:
- **Smart Column Mapping**: Automatically maps Portuguese Excel columns to database fields
- **Data Validation**: Comprehensive validation using Zod schemas
- **Batch Processing**: Handles large files with configurable batch sizes
- **Error Handling**: Detailed error tracking with row-level precision
- **Progress Tracking**: Real-time import progress monitoring

### 3. API Endpoints (`src/app/api/import/`)

#### Endpoints:
- **POST /api/import/upload**: Main import endpoint
- **POST /api/import/analyze**: File analysis and preview
- **GET /api/import/history**: Import history and session details
- **DELETE /api/import/history**: Cancel import sessions

#### Features:
- File validation (type, size limits)
- Multi-part form data handling
- Real-time progress tracking
- Comprehensive error responses

### 4. Admin Interface (`src/components/admin/`)

#### Components:
- **ImportTool.tsx**: Main import interface with multi-step workflow
- **ImportConfigPanel.tsx**: Configuration options (season, conflict resolution)
- **ImportPreview.tsx**: Data preview and validation results
- **ImportHistory.tsx**: Import session history and error details

#### User Experience:
- **Drag & Drop**: Intuitive file upload
- **Multi-Step Workflow**: Upload → Configure → Preview → Import
- **Real-time Validation**: Live feedback on data quality
- **Progress Visualization**: Step-by-step progress tracking
- **Error Reporting**: Detailed error analysis and reporting

## Excel Data Structure Support

### Supported File Formats:
- `.xlsx` (Excel 2007+)
- `.xls` (Legacy Excel)
- `.xlsm` (Macro-enabled Excel)

### Expected Data Structure:
The system expects Excel files with Portuguese column headers matching the farm assessment structure:

#### Required Fields:
- **Cluster:** (Cluster identification)
- **Nome Fazenda:** (Farm name)  
- **ID AAA:** (AAA identification code)

#### Optional Fields (62 total):
- Farm physical attributes (area, irrigation, plots)
- Management KPIs (productivity, costs, yields)
- Sustainability metrics (certifications, practices)
- Financial data (costs, revenues, margins)
- Quality measurements and processing details

### Column Mapping Features:
- **Fuzzy Matching**: Handles variations in column names
- **Encoding Support**: Manages Portuguese accents and special characters
- **Data Transformation**: Automatic data type conversion (numbers, booleans, dates)
- **Validation**: Value validation with custom rules

## Import Process Workflow

### 1. File Upload & Analysis
```
User uploads Excel file → File validation → Structure analysis → Column mapping
```

### 2. Configuration
```
Select target season → Choose conflict resolution → Set batch size → Validation mode
```

### 3. Data Preview
```
Show sample data → Validation results → Column mapping review → Import confirmation
```

### 4. Import Execution
```
Create import session → Process in batches → Track progress → Handle errors → Complete
```

## Configuration Options

### Target Season:
- **Safra 2024/2025**: Historical data import
- **Safra 2025/2026**: Current season data

### Conflict Resolution:
- **Skip**: Skip existing records (recommended)
- **Update**: Update existing records with new data
- **Error**: Stop import on conflicts

### Import Modes:
- **Full Import**: Complete database import
- **Validation Only**: Data validation without import

### Advanced Options:
- **Batch Size**: 50-500 rows per batch
- **Progress Tracking**: Real-time progress updates
- **Error Logging**: Comprehensive error details

## Error Handling & Validation

### Validation Levels:
1. **File Format**: Excel file structure validation
2. **Column Mapping**: Required field presence check
3. **Data Types**: Value type and range validation
4. **Business Rules**: Farm-specific validation rules
5. **Database Constraints**: Primary key and referential integrity

### Error Types:
- **Validation Errors**: Data format and value issues
- **Conversion Errors**: Data transformation failures
- **Constraint Errors**: Database constraint violations
- **Duplicate Errors**: Existing record conflicts

### Error Recovery:
- **Partial Import**: Import valid rows, skip invalid ones
- **Error Reports**: Detailed error logs with row/column information
- **Retry Mechanism**: Ability to fix and re-import failed data

## File Location & Data Source

### Excel File Location:
```
C:\Users\luizg\Wolthers & Associates\NespressoBTWA - 09_Módulo de Intervenção\
```

### Key Files:
- **Consolidado_Wolthers.xlsm**: Main consolidated data file
- **DB/ folder**: Individual farm assessment files (MI_*.xlsx)
- **KPI/ folder**: KPI and consolidated reports

### Data Volume:
- **100+ individual farm files**
- **Thousands of assessment records**
- **62 data fields per record**

## Usage Instructions

### For Administrators:

1. **Access Import Tool**:
   ```
   Navigate to: /admin/import
   ```

2. **Upload Excel File**:
   - Drag and drop or click to browse
   - File size limit: 10MB
   - Supported formats: .xlsx, .xls, .xlsm

3. **Configure Import**:
   - Select target season (2024/2025 for historical data)
   - Choose conflict resolution strategy
   - Set validation mode if needed

4. **Preview & Validate**:
   - Review column mapping
   - Check data sample
   - Analyze validation results

5. **Execute Import**:
   - Monitor real-time progress
   - Review completion results
   - Check error reports if needed

### For Developers:

```typescript
import { dataImportService } from '@/lib/data-import';

// Analyze file
const analysis = await dataImportService.analyzeFile(buffer, filename);

// Import data
const result = await dataImportService.importData(buffer, filename, {
  targetSeason: '2024_2025',
  conflictResolution: 'skip',
  validateOnly: false,
  batchSize: 100
});
```

## Performance Considerations

### Optimization Features:
- **Batch Processing**: Configurable batch sizes for memory efficiency
- **Streaming**: Large file processing without memory overflow
- **Database Indexing**: Optimized indexes for import operations
- **Connection Pooling**: Efficient database connection management

### Scalability:
- **Large File Support**: Handles files with thousands of rows
- **Memory Management**: Efficient memory usage during processing
- **Progress Tracking**: Real-time progress without performance impact
- **Error Collection**: Efficient error aggregation and reporting

## Security & Data Integrity

### Data Protection:
- **File Validation**: Strict file type and size validation
- **Data Sanitization**: Input cleaning and validation
- **SQL Injection Prevention**: Parameterized queries
- **Error Information**: Controlled error message exposure

### Data Integrity:
- **Transaction Management**: Atomic import operations
- **Rollback Capability**: Failed import rollback
- **Constraint Enforcement**: Database constraint validation
- **Audit Trail**: Complete import session logging

## Monitoring & Troubleshooting

### Import Session Tracking:
- **Session Status**: Real-time import status
- **Progress Monitoring**: Step-by-step progress tracking
- **Time Tracking**: Import duration measurement
- **Resource Usage**: File size and row count tracking

### Error Analysis:
- **Error Classification**: Categorized error types
- **Row-level Details**: Precise error location
- **Value Context**: Original value preservation
- **Resolution Guidance**: Error-specific recommendations

### Historical Analysis:
- **Import History**: Complete session history
- **Success Metrics**: Success/failure statistics
- **Performance Trends**: Import performance over time
- **Error Patterns**: Common error analysis

## Dependencies

### Core Libraries:
- **ExcelJS**: Excel file processing
- **Zod**: Data validation schemas
- **Supabase**: Database operations
- **React Dropzone**: File upload interface

### Development Dependencies:
- **TypeScript**: Type safety
- **Next.js**: Full-stack framework
- **Tailwind CSS**: UI styling
- **Lucide React**: Icons

## Future Enhancements

### Planned Features:
1. **Bulk File Processing**: Multiple file import
2. **Template Validation**: Excel template compliance
3. **Data Transformation Rules**: Custom mapping rules
4. **Export Functionality**: Error report exports
5. **Integration APIs**: External system integration
6. **Mobile Support**: Mobile-optimized interface

### Performance Improvements:
1. **Parallel Processing**: Multi-threaded import processing
2. **Caching**: Import session caching
3. **Compression**: File compression support
4. **Background Processing**: Async import jobs

## Support & Maintenance

### Regular Maintenance:
- **Database Cleanup**: Old import session cleanup
- **Performance Monitoring**: Import performance tracking
- **Error Analysis**: Regular error pattern review
- **Capacity Planning**: Storage and performance planning

### Troubleshooting Guide:
1. **File Format Issues**: Check Excel file compatibility
2. **Column Mapping Failures**: Verify Portuguese column names
3. **Validation Errors**: Review data format requirements
4. **Performance Issues**: Adjust batch sizes and timeouts
5. **Database Errors**: Check connection and permissions

---

## Quick Start

1. **Install Dependencies**:
   ```bash
   cd nespresso-platform
   npm install
   ```

2. **Setup Database**:
   ```bash
   # Run migration
   psql -d your_database -f database/migrations/001_create_nespresso_schema.sql
   ```

3. **Configure Environment**:
   ```bash
   # Set Supabase credentials
   NEXT_PUBLIC_SUPABASE_URL=your_supabase_url
   SUPABASE_SERVICE_ROLE_KEY=your_service_key
   ```

4. **Start Development Server**:
   ```bash
   npm run dev
   ```

5. **Access Import Tool**:
   ```
   http://localhost:3000/admin/import
   ```

The comprehensive data import system is now ready to handle the historical Excel data import for the Nespresso AAA Platform!