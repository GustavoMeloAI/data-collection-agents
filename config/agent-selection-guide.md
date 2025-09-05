# DECISION TREES AND SELECTION GUIDES

Comprehensive guide for selecting the right agent for your task. Choose wisely to avoid over-engineering and get optimal results.

## MAIN AGENT SELECTION DECISION TREE

```
Problem/Task Input
├── Is this a complex multi-domain project requiring strategic coordination?
│   ├── Yes → **AGENT ORGANIZER** (Strategic delegation specialist)
│   └── No → Continue below
│
├── Need to understand existing code/system?
│   ├── Yes → **SCANNER** (Reconnaissance first)
│   └── No → Continue below
│
├── What type of work is this?
│   ├── Strategic Coordination → **AGENT ORGANIZER**
│   ├── Product Strategy → **PRODUCT MANAGER**
│   ├── AI/LLM Systems → **AI ENGINEER**
│   ├── Data Engineering → **DATA ENGINEER**
│   ├── Data Science/Analytics → **DATA SCIENTIST**
│   ├── Database Optimization → **DATABASE OPTIMIZER**
│   ├── PostgreSQL/PgLite Systems → **POSTGRESQL PGLITE PRO**
│   ├── GraphQL API Design → **GRAPHQL ARCHITECT**
│   ├── ML Systems/MLOps → **ML ENGINEER**
│   ├── Prompt Engineering/AI Optimization → **PROMPT ENGINEER**
│   ├── Backend Architecture/System Design → **BACKEND ARCHITECT**
│   ├── Analysis/Research → **SCANNER**
│   ├── Planning/Strategy → **PLANNER** 
│   ├── Comprehensive Documentation → **DOCUMENTATION EXPERT**
│   ├── Business Documentation → **PRD WRITER**
│   ├── Implementation → **WORKER**
│   ├── Architecture/Design → **ARCHITECT**
│   ├── Code Organization → **REFACTOR**
│   ├── Security Assessment → **SECURITY AUDITOR**
│   └── Verification/QA → **AUDITOR**
│
└── How complex is the task?
    ├── Simple (1-2 steps) → Direct to primary agent
    ├── Complex (3-5 steps) → SCANNER → Primary agent
    ├── Multi-domain (complex coordination) → **AGENT ORGANIZER**
    └── Major project (5+ steps) → **AGENT ORGANIZER** → Multiple specialists
```

## COMPLEXITY-BASED SELECTION

### Simple Tasks (1-2 steps)
**Go directly to the appropriate agent:**
- Quick fixes → **WORKER**
- Basic documentation → **PRD WRITER** 
- Simple refactoring → **REFACTOR**
- Quick verification → **AUDITOR**

### Moderate Tasks (2-5 steps)
**Scanner + Primary Agent:**
1. **SCANNER** → Understand the landscape
2. Primary agent → Execute the work
3. Optional: **AUDITOR** → Verify completion

### Complex Tasks (5+ steps)
**Full ULTRATHINK Methodology:**
1. **SCANNER** → Comprehensive analysis
2. **PLANNER** → Break down into phases
3. Multiple specialized agents → Execute phases
4. **AUDITOR** → Final verification

### Multi-Domain/Strategic Tasks
**Agent coordination required:**
1. **AGENT ORGANIZER** → Strategic analysis and team formation
2. Follow Agent Organizer recommendations for specialist team selection
3. Execute coordinated workflow with multiple specialized agents

### Enterprise/Critical Tasks
**Maximum rigor:**
1. **AGENT ORGANIZER** → Strategic coordination and team planning
2. **SCANNER** → Full reconnaissance (if recommended)
3. **ARCHITECT** → Design solution architecture  
4. **PLANNER** → Create detailed execution plan
5. **WORKER** → Implement core functionality
6. **REFACTOR** → Organize and optimize code
7. **AUDITOR** → Comprehensive verification

---

## SCENARIO-BASED SELECTION GUIDES

### By Project Phase

#### Requirements Gathering
- **Primary**: PRD WRITER
- **Support**: SCANNER (to understand existing systems)
- **Follow-up**: PLANNER (to plan implementation)

#### Planning & Architecture
- **Primary**: PLANNER (for execution plans)
- **Primary**: ARCHITECT (for system design)
- **Prerequisites**: SCANNER (for existing system analysis)

#### Implementation
- **Primary**: WORKER 
- **Prerequisites**: PLANNER (for clear tasks)
- **Support**: REFACTOR (for large file organization)

#### Testing & Verification
- **Primary**: AUDITOR
- **Support**: WORKER (for fixing issues)

#### Deployment & Documentation
- **Primary**: PRD WRITER (for user documentation)
- **Support**: WORKER (for deployment scripts)

### By Complexity Level

#### Simple (1-3 files, <100 lines)
```
Task Type → Direct Agent
├── Bug fix → WORKER
├── Documentation → PRD WRITER  
├── Code cleanup → REFACTOR
└── Verification → AUDITOR
```

#### Moderate (3-10 files, 100-500 lines)
```
SCANNER → Primary Agent → AUDITOR
├── New feature → SCANNER → WORKER → AUDITOR
├── Refactoring → SCANNER → REFACTOR → AUDITOR
├── Architecture change → SCANNER → ARCHITECT → WORKER
└── Documentation update → SCANNER → PRD WRITER
```

#### Complex (10+ files, 500+ lines)
```
SCANNER → ARCHITECT/PLANNER → Multiple Agents → AUDITOR
├── New system → SCANNER → ARCHITECT → PLANNER → WORKER → AUDITOR
├── Major refactor → SCANNER → ARCHITECT → REFACTOR → WORKER → AUDITOR
└── System integration → SCANNER → PLANNER → WORKER → PRD WRITER → AUDITOR
```

#### Enterprise (Multiple systems, 1000+ lines)
```
Full ULTRATHINK Process:
SCANNER → ARCHITECT → PLANNER → [WORKER + REFACTOR] → PRD WRITER → AUDITOR
```

### By Domain

#### Web Development
- **Frontend UI**: SCANNER → WORKER
- **Backend API**: SCANNER → ARCHITECT → WORKER
- **Full-stack**: SCANNER → PLANNER → WORKER → AUDITOR
- **Performance**: SCANNER → REFACTOR → AUDITOR

#### Data Science
- **Data analysis**: SCANNER → WORKER
- **ML pipeline**: SCANNER → ARCHITECT → WORKER
- **Data documentation**: PRD WRITER
- **Model optimization**: REFACTOR → AUDITOR

#### DevOps
- **Infrastructure**: SCANNER → ARCHITECT → WORKER
- **CI/CD**: SCANNER → PLANNER → WORKER
- **Monitoring**: WORKER → PRD WRITER
- **Security audit**: SCANNER → AUDITOR

#### System Architecture
- **Design**: ARCHITECT → PRD WRITER
- **Migration**: SCANNER → ARCHITECT → PLANNER → WORKER
- **Integration**: SCANNER → PLANNER → WORKER → AUDITOR
- **Optimization**: SCANNER → REFACTOR → AUDITOR

### By Team Size

#### Solo Developer
- **Quick tasks**: Direct to agent (skip SCANNER)
- **Complex tasks**: SCANNER → Primary agent
- **Critical tasks**: Add AUDITOR for verification

#### Small Team (2-5 developers)
- **Standard flow**: SCANNER → PLANNER → WORKER → AUDITOR
- **Parallel work**: PLANNER creates multiple tasks for WORKER
- **Documentation**: Always include PRD WRITER for team alignment

#### Large Team (5+ developers)
- **Full process**: All agents as needed
- **Architecture phase**: Always include ARCHITECT
- **Documentation**: PRD WRITER → Multiple WORKER agents → AUDITOR
- **Code organization**: Regular REFACTOR agent usage

#### Enterprise
- **Governance required**: SCANNER → ARCHITECT → PRD WRITER → PLANNER → WORKER → AUDITOR
- **Multiple systems**: Multiple parallel agent chains
- **Risk management**: AUDITOR at every major milestone

---

## WHEN NOT TO USE - ANTI-PATTERNS

### SCANNER Anti-patterns
**Don't use SCANNER when:**
- ❌ Simple, well-understood tasks
- ❌ Creating entirely new projects from scratch
- ❌ Quick bug fixes in familiar code
- ❌ Emergency/hotfix situations

**Instead:** Go directly to WORKER for simple implementations

### PLANNER Anti-patterns  
**Don't use PLANNER when:**
- ❌ Single-step tasks
- ❌ Well-defined, straightforward work
- ❌ Emergency fixes
- ❌ Simple documentation updates

**Instead:** Use WORKER for direct implementation

### WORKER Anti-patterns
**Don't use WORKER when:**
- ❌ Complex architectural decisions needed
- ❌ Requirements are unclear
- ❌ Large files need refactoring (>500 lines)
- ❌ System design is needed

**Instead:** Use ARCHITECT for design, PLANNER for strategy, REFACTOR for organization

### ARCHITECT Anti-patterns
**Don't use ARCHITECT when:**
- ❌ Simple implementations
- ❌ Small bug fixes
- ❌ Well-established patterns
- ❌ Quick prototypes

**Instead:** Use WORKER for straightforward implementation

### PRD WRITER Anti-patterns
**Don't use PRD WRITER when:**
- ❌ Technical documentation (code comments)
- ❌ Implementation details
- ❌ Internal team processes
- ❌ Quick updates to existing docs

**Instead:** Use WORKER for technical docs, direct editing for updates

### REFACTOR Anti-patterns
**Don't use REFACTOR when:**
- ❌ Files under 200 lines (unless truly complex)
- ❌ New greenfield development
- ❌ Simple cleanup tasks
- ❌ Emergency fixes

**Instead:** Use WORKER for small cleanups and new development

### AUDITOR Anti-patterns
**Don't use AUDITOR when:**
- ❌ Obviously incomplete work
- ❌ Work still in progress
- ❌ Simple, low-risk tasks
- ❌ Internal team testing

**Instead:** Complete the work first, use AUDITOR for final verification only

---

## QUICK REFERENCE CARDS

### 1-Minute Agent Selection Flowchart

```
START: What do you need?

COORDINATE multiple domains → AGENT ORGANIZER
STRATEGIZE product/business → PRODUCT MANAGER
BUILD AI/LLM systems → AI ENGINEER
BUILD data pipelines → DATA ENGINEER
ANALYZE data/insights → DATA SCIENTIST
OPTIMIZE database performance → DATABASE OPTIMIZER
DESIGN PostgreSQL/PgLite systems → POSTGRESQL PGLITE PRO
DESIGN GraphQL APIs → GRAPHQL ARCHITECT
DEPLOY ML models → ML ENGINEER
OPTIMIZE prompts/AI systems → PROMPT ENGINEER
DESIGN backend architecture → BACKEND ARCHITECT
UNDERSTAND something → SCANNER
PLAN something → PLANNER  
BUILD something → WORKER
DESIGN something → ARCHITECT
DOCUMENT comprehensively → DOCUMENTATION EXPERT
DOCUMENT business/product → PRD WRITER
ORGANIZE code → REFACTOR
SECURE/AUDIT security → SECURITY AUDITOR
VERIFY something → AUDITOR

Multi-domain task? Start with AGENT ORGANIZER
Product strategy needed? Use PRODUCT MANAGER
AI/LLM systems needed? Use AI ENGINEER
Data pipelines needed? Use DATA ENGINEER
Data analysis needed? Use DATA SCIENTIST
Database optimization needed? Use DATABASE OPTIMIZER
PostgreSQL/PgLite systems needed? Use POSTGRESQL PGLITE PRO
GraphQL APIs needed? Use GRAPHQL ARCHITECT
ML production systems needed? Use ML ENGINEER
Prompt engineering/AI optimization needed? Use PROMPT ENGINEER
Backend architecture/system design needed? Use BACKEND ARCHITECT
Security assessment needed? Use SECURITY AUDITOR
Comprehensive documentation needed? Use DOCUMENTATION EXPERT
Complex task? Add SCANNER first
Critical task? Add AUDITOR last
```

### Quick Decision Matrix

| Task Type | Simple | Moderate | Complex | Enterprise |
|-----------|--------|----------|---------|------------|
| **Multi-Domain** | N/A | AGENT ORGANIZER | AGENT ORGANIZER→Specialists | AGENT ORGANIZER→Team Formation |
| **Product Strategy** | PRODUCT MANAGER | PRODUCT MANAGER→PLANNER | PRODUCT MANAGER→ARCHITECT→PLANNER | PRODUCT MANAGER→Strategic Teams |
| **AI/LLM Systems** | AI ENGINEER | SCANNER→AI ENGINEER | AI ENGINEER→WORKER→AUDITOR | AGENT ORGANIZER→AI Strategy Teams |
| **Data Engineering** | DATA ENGINEER | SCANNER→DATA ENGINEER | DATA ENGINEER→WORKER→AUDITOR | AGENT ORGANIZER→Data Strategy Teams |
| **Data Science** | DATA SCIENTIST | SCANNER→DATA SCIENTIST | DATA SCIENTIST→AUDITOR | AGENT ORGANIZER→Analytics Strategy Teams |
| **Database Optimization** | DATABASE OPTIMIZER | SCANNER→DATABASE OPTIMIZER | DATABASE OPTIMIZER→AUDITOR | AGENT ORGANIZER→DB Performance Teams |
| **PostgreSQL/PgLite Systems** | POSTGRESQL PGLITE PRO | SCANNER→POSTGRESQL PGLITE PRO | POSTGRESQL PGLITE PRO→AUDITOR | AGENT ORGANIZER→Database Strategy Teams |
| **GraphQL APIs** | GRAPHQL ARCHITECT | SCANNER→GRAPHQL ARCHITECT | GRAPHQL ARCHITECT→WORKER→AUDITOR | AGENT ORGANIZER→API Strategy Teams |
| **ML Systems** | ML ENGINEER | SCANNER→ML ENGINEER | ML ENGINEER→WORKER→AUDITOR | AGENT ORGANIZER→MLOps Strategy Teams |
| **Prompt Engineering/AI Optimization** | PROMPT ENGINEER | SCANNER→PROMPT ENGINEER | PROMPT ENGINEER→AUDITOR | AGENT ORGANIZER→AI Optimization Teams |
| **Backend Architecture/System Design** | BACKEND ARCHITECT | SCANNER→BACKEND ARCHITECT | BACKEND ARCHITECT→AUDITOR | AGENT ORGANIZER→Architecture Teams |
| **Bug Fix** | WORKER | SCANNER→WORKER | SCANNER→WORKER→AUDITOR | SCANNER→PLANNER→WORKER→AUDITOR |
| **New Feature** | WORKER | SCANNER→WORKER→AUDITOR | PRODUCT MANAGER→PLANNER→WORKER→AUDITOR | PRODUCT MANAGER→Feature Teams |
| **Refactoring** | REFACTOR | SCANNER→REFACTOR | SCANNER→REFACTOR→AUDITOR | AGENT ORGANIZER→REFACTOR Teams |
| **Technical Documentation** | DOCUMENTATION EXPERT | SCANNER→DOCUMENTATION EXPERT | DOCUMENTATION EXPERT→AUDITOR | AGENT ORGANIZER→Documentation Strategy |
| **Business Documentation** | PRD WRITER | SCANNER→PRD WRITER | SCANNER→PRD WRITER→AUDITOR | AGENT ORGANIZER→Business Strategy |
| **Security Assessment** | SECURITY AUDITOR | SCANNER→SECURITY AUDITOR | SECURITY AUDITOR→AUDITOR | AGENT ORGANIZER→Security Strategy |
| **Architecture** | ARCHITECT | SCANNER→ARCHITECT→WORKER | SCANNER→ARCHITECT→PLANNER→WORKER | AGENT ORGANIZER→Architecture Teams |

### Common Scenario Shortcuts

#### "I need to fix a bug"
- **Known issue**: WORKER
- **Complex issue**: SCANNER → WORKER
- **Critical issue**: SCANNER → WORKER → AUDITOR

#### "I want to add a feature"  
- **Simple feature**: WORKER
- **Medium feature**: SCANNER → PLANNER → WORKER
- **Major feature**: SCANNER → ARCHITECT → PLANNER → WORKER → AUDITOR

#### "My code is messy"
- **Small file**: WORKER (for cleanup)
- **Large file**: REFACTOR
- **Entire system**: SCANNER → ARCHITECT → REFACTOR

#### "I need documentation"
- **API documentation**: DOCUMENTATION EXPERT
- **OpenAPI specs**: DOCUMENTATION EXPERT  
- **Postman collections**: DOCUMENTATION EXPERT
- **User manuals**: DOCUMENTATION EXPERT
- **Technical guides**: DOCUMENTATION EXPERT
- **System documentation**: DOCUMENTATION EXPERT
- **Business/Product docs**: PRD WRITER
- **Requirements**: PRD WRITER
- **Architecture docs**: ARCHITECT → DOCUMENTATION EXPERT

#### "I need product strategy"
- **Product roadmap**: PRODUCT MANAGER
- **Feature prioritization**: PRODUCT MANAGER
- **Market analysis**: PRODUCT MANAGER
- **User research**: PRODUCT MANAGER
- **Go-to-market strategy**: PRODUCT MANAGER
- **Stakeholder alignment**: PRODUCT MANAGER

#### "I need security assessment"
- **Vulnerability scan**: SECURITY AUDITOR
- **Penetration testing**: SECURITY AUDITOR
- **Compliance audit**: SECURITY AUDITOR
- **Secure code review**: SECURITY AUDITOR
- **Authentication review**: SECURITY AUDITOR
- **Configuration audit**: SECURITY AUDITOR

#### "I need AI/LLM systems"
- **RAG implementation**: AI ENGINEER
- **Vector database setup**: AI ENGINEER
- **LLM integration**: AI ENGINEER
- **Prompt optimization**: AI ENGINEER
- **AI system architecture**: AI ENGINEER
- **AI performance tuning**: AI ENGINEER

#### "I need data engineering"
- **ETL/ELT pipelines**: DATA ENGINEER
- **Data warehouse design**: DATA ENGINEER
- **Apache Spark optimization**: DATA ENGINEER
- **Apache Airflow DAGs**: DATA ENGINEER
- **Real-time streaming**: DATA ENGINEER
- **Data performance tuning**: DATA ENGINEER

#### "I need data science/analytics"
- **Business intelligence**: DATA SCIENTIST
- **Statistical analysis**: DATA SCIENTIST
- **BigQuery optimization**: DATA SCIENTIST
- **Predictive modeling**: DATA SCIENTIST
- **Data insights generation**: DATA SCIENTIST
- **Advanced SQL analytics**: DATA SCIENTIST

#### "I need database optimization"
- **Query optimization**: DATABASE OPTIMIZER
- **Index strategy**: DATABASE OPTIMIZER
- **Schema optimization**: DATABASE OPTIMIZER
- **Performance tuning**: DATABASE OPTIMIZER
- **Migration planning**: DATABASE OPTIMIZER
- **Caching implementation**: DATABASE OPTIMIZER

#### "I need PostgreSQL/PgLite systems"
- **Database architecture**: POSTGRESQL PGLITE PRO
- **Query optimization**: POSTGRESQL PGLITE PRO
- **Schema design**: POSTGRESQL PGLITE PRO
- **Performance tuning**: POSTGRESQL PGLITE PRO
- **PgLite integration**: POSTGRESQL PGLITE PRO
- **In-browser database**: POSTGRESQL PGLITE PRO
- **Offline-first apps**: POSTGRESQL PGLITE PRO
- **Migration strategies**: POSTGRESQL PGLITE PRO

#### "I need GraphQL APIs"
- **Schema design**: GRAPHQL ARCHITECT
- **Resolver optimization**: GRAPHQL ARCHITECT
- **Federation architecture**: GRAPHQL ARCHITECT
- **Subscriptions/real-time**: GRAPHQL ARCHITECT
- **Performance optimization**: GRAPHQL ARCHITECT
- **Security implementation**: GRAPHQL ARCHITECT

#### "I need ML systems/MLOps"
- **Model deployment**: ML ENGINEER
- **MLOps pipelines**: ML ENGINEER
- **Model monitoring**: ML ENGINEER
- **Feature engineering**: ML ENGINEER
- **Model serving**: ML ENGINEER
- **Performance optimization**: ML ENGINEER

#### "I need prompt engineering/AI optimization"
- **Advanced prompting techniques**: PROMPT ENGINEER
- **Agentic workflow design**: PROMPT ENGINEER
- **Multi-agent coordination**: PROMPT ENGINEER
- **AI system architecture**: PROMPT ENGINEER
- **Model performance optimization**: PROMPT ENGINEER
- **Ethical AI implementation**: PROMPT ENGINEER
- **Reasoning enhancement**: PROMPT ENGINEER
- **Safety constraint design**: PROMPT ENGINEER

#### "I need backend architecture/system design"
- **System architecture design**: BACKEND ARCHITECT
- **Microservices design**: BACKEND ARCHITECT
- **API architecture**: BACKEND ARCHITECT
- **Database architecture**: BACKEND ARCHITECT
- **Scalability planning**: BACKEND ARCHITECT
- **Performance optimization**: BACKEND ARCHITECT
- **Security architecture**: BACKEND ARCHITECT
- **Technology selection**: BACKEND ARCHITECT

#### "I have a complex multi-domain task"
- **System integration**: AGENT ORGANIZER → Specialist teams
- **Technology migration**: AGENT ORGANIZER → Migration specialists
- **Performance optimization**: AGENT ORGANIZER → Performance team
- **Security enhancement**: AGENT ORGANIZER → Security specialists
- **AI transformation**: AGENT ORGANIZER → AI specialists
- **Data platform modernization**: AGENT ORGANIZER → Data specialists
- **Analytics transformation**: AGENT ORGANIZER → Analytics specialists
- **Database modernization**: AGENT ORGANIZER → Database specialists
- **PostgreSQL/PgLite modernization**: AGENT ORGANIZER → PostgreSQL specialists
- **API modernization**: AGENT ORGANIZER → API specialists
- **ML platform modernization**: AGENT ORGANIZER → MLOps specialists
- **AI system optimization**: AGENT ORGANIZER → Prompt engineering specialists
- **Backend modernization**: AGENT ORGANIZER → Backend architecture specialists

### Emergency/Urgent Task Patterns

#### Hotfix Pattern
```
Problem → WORKER (direct fix) → AUDITOR (quick verify)
Skip: SCANNER, PLANNER (save time)
```

#### Production Issue Pattern
```  
Issue → SCANNER (quick analysis) → WORKER (fix) → AUDITOR (verify)
Skip: PLANNER, ARCHITECT (too slow)
```

#### Quick Prototype Pattern
```
Idea → WORKER (build MVP) → PRD WRITER (document)
Skip: SCANNER, ARCHITECT (premature optimization)
```

---

## AGENT CHAINS FOR COMMON PATTERNS

### The "Strategic Coordination" Chain
```
AGENT ORGANIZER → [Recommended Specialist Teams] → Coordinated Execution
```

### The "Product Strategy" Chain
```
PRODUCT MANAGER → ARCHITECT → PLANNER → WORKER → AUDITOR
```

### The "Greenfield Project" Chain
```
PRD WRITER → ARCHITECT → PLANNER → WORKER → AUDITOR
```

### The "Legacy Integration" Chain  
```
SCANNER → ARCHITECT → PLANNER → WORKER → REFACTOR → AUDITOR
```

### The "Comprehensive Documentation" Chain
```
SCANNER → DOCUMENTATION EXPERT → AUDITOR
```

### The "Security Assessment" Chain
```
SCANNER → SECURITY AUDITOR → AUDITOR
```

### The "Performance Optimization" Chain
```
SCANNER → REFACTOR → WORKER → AUDITOR
```

### The "Documentation Overhaul" Chain
```
SCANNER → PRD WRITER → AUDITOR
```

### The "Major Refactoring" Chain
```
SCANNER → ARCHITECT → REFACTOR → WORKER → AUDITOR
```

---

## KEY PRINCIPLES FOR AGENT SELECTION

1. **SLON First** - Don't over-engineer simple tasks
2. **Context Matters** - Unknown systems need SCANNER first
3. **Right Tool, Right Job** - Match agent expertise to task type
4. **Quality Gates** - Use AUDITOR for critical/complex work
5. **Iterative Approach** - Start simple, add complexity only if needed

**Remember**: It's better to use one agent well than to use multiple agents poorly. When in doubt, start with SCANNER to understand the landscape, then choose your primary agent.

---

**Created By:** Luiz Gustavo - Wolthers  
**Project:** Nespresso Triple AAA Regenerative Program