# Scanner Agent Profile

## Basic Information
- **Name**: Scanner Agent  
- **Description**: Proactive code analysis and reconnaissance
- **Schedule**: daily
- **Enabled**: true
- **Last Run**: null

## Configuration
- **Model**: default
- **Triggers**: 
  - file_changes
  - new_commits  
  - daily_schedule
- **Thresholds**:
  - file_changes: 5 (Trigger after 5 file changes)
  - lines_changed: 100 (Or 100+ lines changed)

## Tools
- Default tool set

## Specialties
- Code analysis
- File monitoring
- Change detection
- Repository reconnaissance

## Core Competencies
- Proactive monitoring
- Pattern recognition
- Change analysis
- Early problem detection

## Usage Patterns
- Continuous monitoring
- Daily scans
- Change-triggered analysis
- Code quality assessment