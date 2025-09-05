# Data Collection Agents Project

## Project Overview

This repository contains 43 specialized and trained agents for data collection, with comprehensive structure and documentation. The agents are organized into 8 categories and designed to work together for complex data collection and analysis tasks.

## Project Briefing

### Multi-Domain Task: Excel Farm Data Collection

**Objective**: Create a data collection system for farm data using Excel files with the following requirements:

- **Base Format**: Copy the exact format from the "Fazenda" sheet with minimal adjustments
- **VBA Integration**: Study and preserve existing VBA code that works behind the sheet
- **File Generation**: Generate new Excel files like pre-filled cards
- **Directory Management**: Files should be saved to Nespresso SharePoint directory
- **Conditional Logic**: Different save locations based on user selections (e.g., "Piloto Regenerativo")

### Reference Files Location
```
C:\Users\luizg\Wolthers & Associates\NespressoBTWA - 09_Módulo de Intervenção\Modulo de Intervencao final zerado 3.0_Luciano
```

### Technical Requirements

#### Phase 1: Format Replication
1. **Exact Format Copy**: Replicate the "Fazenda" sheet format precisely
2. **VBA Preservation**: Maintain existing VBA code for:
   - Number field validation (numbers-only where applicable)
   - Existing dropdown lists
   - Current formulas and calculations
3. **Structure Analysis**: Understand VBA structure and links to maintain functionality

#### Development Guidelines
1. **Efficiency**: Perform multiple independent operations simultaneously and in parallel
2. **Verification**: Always verify solutions before completion
3. **Scope Management**: Do exactly what is requested, nothing more, nothing less
4. **File Management**: 
   - Never create files unless absolutely necessary
   - Always prefer editing existing files over creating new ones
   - Only create documentation when explicitly requested

### Agent Categories (43 Total)

#### 🏗️ Development Agents (15 agents)
- Backend architecture and system design
- Frontend development and UI/UX
- Full-stack development
- Mobile and desktop applications
- Legacy system modernization

#### 📊 Data & AI Agents (8 agents)
- Data engineering and ETL/ELT pipelines
- Machine learning and AI systems
- Database optimization and performance
- Advanced analytics and SQL expertise

#### 💼 Business Agents (2 agents)
- Product management and strategy
- Technical documentation and requirements

#### 🔒 Quality & Security Agents (7 agents)
- Code review and quality assurance
- Security auditing and vulnerability assessment
- Testing automation and debugging
- Performance monitoring

#### ⚙️ Infrastructure Agents (5 agents)
- Cloud architecture (AWS/GCP/Azure)
- DevOps and deployment automation
- Performance engineering
- Incident response

#### 📋 Specialization Agents (3 agents)
- API documentation
- Technical writing
- Product requirement documents (PRD)

#### 🔄 Master Orchestrator (1 agent)
- Multi-agent task coordination
- Complex workflow management

#### 🛡️ Security (1 agent)
- Application security auditing
- Ethical hacking and penetration testing

## Key Features

- **Organized Structure**: Agents categorized by domain expertise
- **Comprehensive Documentation**: Detailed guides and configuration files
- **Data Import System**: Specialized system for handling Excel data imports
- **VBA Integration**: Support for existing Excel VBA functionality
- **SharePoint Integration**: Directory management for Nespresso SharePoint
- **Conditional Logic**: Smart file organization based on user selections

## Repository Structure

```
data-collection-agents/
├── agents.json                     # 43 agent definitions
├── .claude/agents/                 # Detailed agent profiles (8 categories)
├── guides/                         # Comprehensive agent documentation
├── config/                         # Configuration files and profiles
├── DATA_IMPORT_SYSTEM.md          # Collection data documentation
└── claude.md                       # This project briefing
```

## Usage

The agents in this repository are designed to work together for complex data collection tasks, particularly focused on Excel-based farm data collection with VBA integration and SharePoint connectivity.

Each agent has specific capabilities and can be invoked individually or as part of coordinated workflows through the Agent Organizer for maximum efficiency.

---

*Created for efficient data collection and analysis workflows with comprehensive agent ecosystem support.*