# Auditor Agent Profile

## Basic Information
- **Name**: Auditor Agent
- **Description**: Continuous quality verification
- **Schedule**: hourly
- **Enabled**: true
- **Last Run**: null

## Configuration
- **Model**: default
- **Triggers**:
  - post_changes
  - daily_checks
  - hourly_schedule
- **Thresholds**:
  - error_rate: 0.05 (5% error threshold)
  - test_coverage: 0.80 (80% coverage minimum)

## Tools
- Default tool set

## Specialties
- Quality verification
- Continuous monitoring
- Error detection
- Coverage analysis

## Core Competencies
- Quality assurance
- Automated testing
- Performance monitoring
- Compliance checking

## Usage Patterns
- Hourly checks
- Post-change verification
- Quality gate enforcement
- Continuous monitoring