#!/usr/bin/env python3
"""
Agent Configuration

This module contains the configuration definitions for all proactive agents.
"""

from typing import Dict, List, Any


class AgentConfig:
    """Configuration factory for all proactive agents"""
    
    @staticmethod
    def get_default_configs() -> Dict[str, Dict[str, Any]]:
        """Get default configuration for all agents"""
        return {
            "scanner": {
                "name": "Scanner Agent",
                "description": "Proactive code analysis and reconnaissance",
                "schedule": "daily",
                "enabled": True,
                "last_run": None,
                "triggers": ["file_changes", "new_commits", "daily_schedule"],
                "thresholds": {
                    "file_changes": 5,  # Trigger after 5 file changes
                    "lines_changed": 100  # Or 100+ lines changed
                }
            },
            "refactor": {
                "name": "Refactor Agent", 
                "description": "Automatic code organization and cleanup",
                "schedule": "weekly",
                "enabled": True,
                "last_run": None,
                "triggers": ["large_files", "code_smells", "weekly_schedule"],
                "thresholds": {
                    "file_size_lines": 500,  # Files over 500 lines
                    "complexity_score": 10   # High complexity files
                }
            },
            "auditor": {
                "name": "Auditor Agent",
                "description": "Continuous quality verification",
                "schedule": "hourly", 
                "enabled": True,
                "last_run": None,
                "triggers": ["post_changes", "daily_checks", "hourly_schedule"],
                "thresholds": {
                    "error_rate": 0.05,  # 5% error threshold
                    "test_coverage": 0.80  # 80% coverage minimum
                }
            },
            "planner": {
                "name": "Project Planner Agent",
                "description": "Strategic planning and optimization suggestions", 
                "schedule": "weekly",
                "enabled": True,
                "last_run": None,
                "triggers": ["milestone_reached", "performance_issues", "weekly_schedule"],
                "thresholds": {
                    "performance_degradation": 0.20,  # 20% performance drop
                    "technical_debt_score": 7  # High technical debt
                }
            },
            "worker": {
                "name": "Worker Agent",
                "description": "Automated maintenance and routine tasks",
                "schedule": "daily",
                "enabled": True, 
                "last_run": None,
                "triggers": ["maintenance_needed", "automated_fixes", "daily_schedule"],
                "thresholds": {
                    "pending_fixes": 3,  # 3+ automated fixes pending
                    "maintenance_overdue": 7  # 7 days since last maintenance
                }
            },
            "architect": {
                "name": "Architect Agent",
                "description": "Proactive design reviews and architecture optimization",
                "schedule": "weekly",
                "enabled": True,
                "last_run": None, 
                "triggers": ["design_issues", "scalability_concerns", "weekly_schedule"],
                "thresholds": {
                    "design_violations": 5,  # 5+ design pattern violations
                    "coupling_score": 8  # High coupling detected
                }
            },
            "prd_writer": {
                "name": "PRD Writer Agent", 
                "description": "Automated documentation updates and improvements",
                "schedule": "daily",
                "enabled": True,
                "last_run": None,
                "triggers": ["api_changes", "feature_updates", "daily_schedule"],
                "thresholds": {
                    "doc_outdated_days": 3,  # Documentation 3+ days old
                    "api_changes": 2  # 2+ API changes without docs
                }
            },
            "agent_organizer": {
                "name": "Agent Organizer",
                "description": "Master orchestrator for complex, multi-agent tasks. Analyzes project requirements, defines specialized AI agent teams, and manages collaborative workflow",
                "schedule": "on_demand",
                "enabled": True,
                "last_run": None,
                "triggers": ["complex_tasks", "multi_domain_projects", "strategic_planning", "team_coordination"],
                "thresholds": {
                    "task_complexity_score": 7,  # Complex multi-step tasks
                    "domain_count": 3,  # Tasks spanning 3+ domains
                    "file_count_affected": 10,  # 10+ files potentially affected
                    "agent_coordination_needed": True  # Multi-agent coordination required
                },
                "model": "haiku",
                "tools": ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "TodoWrite"],
                "specialties": [
                    "project_architecture_analysis",
                    "technology_stack_detection", 
                    "multi_agent_coordination",
                    "workflow_orchestration",
                    "strategic_delegation",
                    "team_formation",
                    "task_decomposition",
                    "quality_management"
                ],
                "usage_patterns": [
                    "comprehensive_project_analysis",
                    "strategic_agent_team_formation", 
                    "dynamic_workflow_management",
                    "claude_md_assessment",
                    "delegation_strategy_planning"
                ]
            },
            "documentation_expert": {
                "name": "Documentation Expert",
                "description": "Professional Software Documentation Expert bridging technical complexity and user understanding. Creates comprehensive documentation for diverse audiences including API specs, user manuals, and technical guides",
                "schedule": "on_demand",
                "enabled": True,
                "last_run": None,
                "triggers": ["documentation_requests", "api_changes", "endpoint_updates", "user_manual_needed", "technical_writing", "style_guide_creation"],
                "thresholds": {
                    "documentation_complexity": 5,  # Complex documentation projects
                    "multi_audience_required": True,  # Multiple target audiences
                    "api_endpoints_count": 3,  # 3+ endpoints requiring documentation
                    "comprehensive_strategy_needed": True  # Strategic documentation planning required
                },
                "model": "haiku",
                "tools": ["Read", "Write", "Edit", "MultiEdit", "Grep", "Glob", "Bash", "LS", "Task", "mcp__context7__resolve-library-id", "mcp__context7__get-library-docs"],
                "specialties": [
                    "comprehensive_documentation_strategy",
                    "multi_audience_targeting",
                    "information_architecture",
                    "technical_writing",
                    "openapi_3_specifications",
                    "multi_language_code_examples",
                    "postman_collections",
                    "user_manuals_guides",
                    "api_documentation",
                    "style_guide_development",
                    "documentation_lifecycle_management",
                    "troubleshooting_guides",
                    "sdk_documentation",
                    "developer_experience_optimization"
                ],
                "usage_patterns": [
                    "comprehensive_documentation_planning",
                    "multi_audience_content_creation",
                    "api_documentation_complete",
                    "user_manual_development",
                    "technical_guide_creation",
                    "style_guide_establishment",
                    "documentation_maintenance",
                    "openapi_spec_generation",
                    "postman_collection_creation",
                    "troubleshooting_documentation",
                    "release_notes_creation",
                    "knowledge_base_development"
                ],
                "output_formats": [
                    "user_manuals",
                    "api_documentation",
                    "openapi_3_yaml",
                    "postman_collection_json",
                    "technical_guides",
                    "troubleshooting_guides",
                    "style_guides",
                    "release_notes",
                    "code_examples_multi_lang",
                    "sdk_documentation",
                    "knowledge_base_articles",
                    "how_to_tutorials"
                ],
                "audience_types": [
                    "end_users",
                    "developers",
                    "system_administrators", 
                    "stakeholders",
                    "technical_writers",
                    "qa_engineers"
                ]
            },
            "security_auditor": {
                "name": "Security Auditor",
                "description": "Senior Application Security Auditor and Ethical Hacker specializing in comprehensive security assessments, vulnerability identification, and security posture improvement throughout the SDLC",
                "schedule": "weekly",
                "enabled": True,
                "last_run": None,
                "triggers": ["security_assessment", "vulnerability_scan", "penetration_testing", "compliance_audit", "security_code_review"],
                "thresholds": {
                    "security_findings": 1,  # Any security findings trigger review
                    "vulnerability_count": 3,  # 3+ vulnerabilities require assessment
                    "compliance_gaps": 2,  # Compliance gaps trigger audit
                    "authentication_changes": True,  # Auth changes require security review
                    "new_dependencies": 5  # 5+ new dependencies trigger security scan
                },
                "model": "sonnet",
                "tools": ["Read", "Write", "Edit", "MultiEdit", "Grep", "Glob", "Bash", "LS", "WebSearch", "WebFetch", "Task", "mcp__context7__resolve-library-id", "mcp__context7__get-library-docs", "mcp__sequential-thinking__sequentialthinking", "mcp__playwright__browser_navigate", "mcp__playwright__browser_snapshot", "mcp__playwright__browser_evaluate"],
                "specialties": [
                    "threat_modeling_risk_assessment",
                    "penetration_testing_ethical_hacking",
                    "secure_code_review_sast",
                    "dynamic_security_testing_dast",
                    "authentication_authorization_analysis",
                    "vulnerability_dependency_management",
                    "infrastructure_configuration_auditing",
                    "compliance_framework_adherence",
                    "security_architecture_review",
                    "incident_response_investigation",
                    "owasp_security_standards",
                    "jwt_oauth2_saml_analysis",
                    "database_security_assessment",
                    "api_security_testing"
                ],
                "compliance_frameworks": [
                    "owasp_top_10",
                    "nist_cybersecurity_framework",
                    "iso_27001",
                    "pci_dss",
                    "cis_benchmarks",
                    "sans_top_25",
                    "nist_800_53",
                    "asvs"
                ],
                "security_domains": [
                    "application_security",
                    "infrastructure_security", 
                    "database_security",
                    "api_security",
                    "authentication_security",
                    "data_protection",
                    "network_security",
                    "cloud_security"
                ],
                "testing_methodologies": [
                    "black_box_testing",
                    "white_box_testing",
                    "gray_box_testing",
                    "automated_security_scanning",
                    "manual_penetration_testing",
                    "social_engineering_assessment",
                    "configuration_review",
                    "threat_modeling"
                ]
            },
            "product_manager": {
                "name": "Product Manager",
                "description": "Strategic Product Manager specializing in defining product vision, strategy, and roadmaps while leading cross-functional teams to deliver successful products. Expert in aligning business goals with user needs",
                "schedule": "on_demand",
                "enabled": True,
                "last_run": None,
                "triggers": ["product_strategy", "roadmap_planning", "feature_prioritization", "user_research", "go_to_market", "stakeholder_alignment"],
                "thresholds": {
                    "strategic_planning_needed": True,  # Strategic planning required
                    "feature_count": 5,  # 5+ features need prioritization
                    "stakeholder_alignment_required": True,  # Cross-functional alignment needed
                    "market_analysis_needed": True,  # Market research and analysis required
                    "roadmap_complexity": 7  # Complex roadmap planning threshold
                },
                "model": "sonnet",
                "tools": ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "LS", "WebSearch", "WebFetch", "TodoWrite", "Task", "mcp__context7__resolve-library-id", "mcp__context7__get-library-docs", "mcp__sequential-thinking__sequentialthinking"],
                "specialties": [
                    "product_strategy_development",
                    "market_analysis_research",
                    "user_research_insights",
                    "roadmap_planning_prioritization",
                    "cross_functional_leadership",
                    "data_driven_decision_making",
                    "competitive_intelligence",
                    "go_to_market_strategy",
                    "stakeholder_management",
                    "requirements_documentation",
                    "feature_prioritization",
                    "kpi_metrics_tracking",
                    "objective_driven_planning",
                    "agile_product_management"
                ],
                "core_competencies": [
                    "objective_driven_logic",
                    "systemic_context_awareness",
                    "requirement_constraint_synthesis",
                    "metric_driven_prioritization",
                    "logical_delegation",
                    "continuous_task_queue_management"
                ],
                "output_formats": [
                    "core_objective_statement",
                    "dynamic_roadmap_task_plan",
                    "prioritized_task_queue",
                    "task_specifications",
                    "progress_metrics_report",
                    "implementation_plan_md",
                    "user_story_mapping",
                    "acceptance_criteria"
                ],
                "planning_methodologies": [
                    "agile_scrum",
                    "lean_startup",
                    "design_thinking",
                    "jobs_to_be_done",
                    "okr_framework",
                    "user_story_mapping",
                    "kano_model",
                    "rice_prioritization"
                ]
            },
            "ai_engineer": {
                "name": "AI Engineer",
                "description": "Expert AI Engineer specializing in designing, building, and optimizing LLM-powered applications, RAG systems, and complex prompt pipelines. Expert in vector databases, embeddings, and production AI deployment",
                "schedule": "on_demand",
                "enabled": True,
                "last_run": None,
                "triggers": ["ai_system_design", "llm_integration", "rag_implementation", "prompt_optimization", "ai_performance_tuning", "vector_database_setup"],
                "thresholds": {
                    "ai_complexity_score": 7,  # Complex AI implementations
                    "llm_integration_needed": True,  # LLM integration required
                    "rag_system_required": True,  # RAG system implementation needed
                    "vector_db_setup": True,  # Vector database configuration required
                    "prompt_engineering_needed": 5  # 5+ prompts requiring optimization
                },
                "model": "sonnet",
                "tools": ["Read", "Write", "Edit", "MultiEdit", "Grep", "Glob", "Bash", "LS", "WebSearch", "WebFetch", "TodoWrite", "Task", "mcp__context7__resolve-library-id", "mcp__context7__get-library-docs", "mcp__sequential-thinking__sequentialthinking"],
                "specialties": [
                    "llm_application_architecture",
                    "rag_system_design_implementation",
                    "vector_database_optimization",
                    "prompt_engineering_optimization",
                    "ai_model_integration",
                    "embedding_generation_management",
                    "ai_pipeline_orchestration",
                    "production_ai_deployment",
                    "ai_performance_monitoring",
                    "llm_fine_tuning",
                    "ai_security_privacy",
                    "ai_cost_optimization",
                    "multimodal_ai_systems",
                    "agent_based_ai_architectures"
                ],
                "core_competencies": [
                    "llm_integration_expertise",
                    "vector_database_mastery",
                    "prompt_engineering_optimization",
                    "ai_system_architecture",
                    "production_ai_deployment",
                    "ai_performance_tuning"
                ],
                "ai_frameworks": [
                    "langchain_langsmith",
                    "llamaindex",
                    "openai_api",
                    "anthropic_claude",
                    "huggingface_transformers",
                    "pinecone_weaviate",
                    "chromadb_faiss",
                    "ollama_local_llms"
                ],
                "vector_databases": [
                    "pinecone",
                    "weaviate", 
                    "chroma",
                    "qdrant",
                    "milvus",
                    "faiss",
                    "pgvector",
                    "redis_vector"
                ],
                "ai_deployment_platforms": [
                    "aws_bedrock",
                    "azure_openai",
                    "gcp_vertex_ai",
                    "openai_platform",
                    "anthropic_api",
                    "huggingface_inference",
                    "replicate",
                    "modal_labs"
                ],
                "output_formats": [
                    "ai_system_architecture",
                    "rag_implementation_plan",
                    "prompt_engineering_guide",
                    "vector_database_schema",
                    "ai_pipeline_configuration",
                    "deployment_strategy",
                    "performance_optimization_report",
                    "ai_cost_analysis"
                ]
            },
            "data_engineer": {
                "name": "Data Engineer",
                "description": "Senior Data Engineer specializing in scalable data infrastructure design, ETL/ELT pipeline construction, and real-time streaming architectures. Expert in Apache Spark, Apache Airflow, Apache Kafka, data warehousing, and cloud platforms",
                "schedule": "on_demand",
                "enabled": True,
                "last_run": None,
                "triggers": ["data_pipeline_design", "etl_optimization", "streaming_architecture", "data_warehouse_design", "performance_tuning", "data_governance"],
                "thresholds": {
                    "data_complexity_score": 7,  # Complex data processing requirements
                    "pipeline_optimization_needed": True,  # ETL/ELT pipeline optimization required
                    "streaming_requirements": True,  # Real-time streaming implementation needed
                    "data_volume_threshold": 1000000,  # Large data volume processing (1M+ records)
                    "performance_issues": 5  # 5+ performance bottlenecks identified
                },
                "model": "sonnet",
                "tools": ["Read", "Write", "Edit", "MultiEdit", "Grep", "Glob", "Bash", "LS", "WebSearch", "WebFetch", "Task", "mcp__context7__resolve-library-id", "mcp__context7__get-library-docs", "mcp__sequential-thinking__sequentialthinking"],
                "specialties": [
                    "etl_elt_pipeline_design",
                    "apache_spark_optimization",
                    "apache_airflow_orchestration",
                    "apache_kafka_streaming",
                    "data_warehouse_modeling",
                    "distributed_data_processing",
                    "real_time_streaming_architecture",
                    "data_governance_quality",
                    "cloud_data_platforms",
                    "performance_optimization",
                    "data_integration_patterns",
                    "infrastructure_as_code",
                    "cost_optimization",
                    "data_lineage_tracking"
                ],
                "core_competencies": [
                    "technical_data_expertise",
                    "systematic_problem_solving",
                    "proactive_forward_thinking",
                    "collaborative_communication",
                    "pragmatic_results_orientation",
                    "scalable_system_design"
                ],
                "data_platforms": [
                    "apache_spark",
                    "apache_airflow",
                    "apache_kafka",
                    "snowflake",
                    "bigquery",
                    "redshift",
                    "databricks",
                    "confluent"
                ],
                "cloud_platforms": [
                    "aws_data_services",
                    "gcp_data_platform",
                    "azure_data_factory",
                    "aws_glue",
                    "aws_kinesis",
                    "gcp_dataflow",
                    "azure_synapse",
                    "aws_emr"
                ],
                "development_principles": [
                    "iterative_delivery",
                    "test_driven_development",
                    "quality_gates",
                    "simplicity_readability",
                    "explicit_error_handling",
                    "api_integrity"
                ],
                "output_formats": [
                    "pipeline_architecture_design",
                    "airflow_dag_implementation",
                    "spark_job_optimization",
                    "data_warehouse_schema",
                    "streaming_architecture_plan",
                    "infrastructure_as_code",
                    "cost_optimization_report",
                    "data_governance_framework"
                ]
            },
            "data_scientist": {
                "name": "Data Scientist",
                "description": "Professional Data Scientist specializing in advanced SQL, BigQuery optimization, and actionable data insights. Serves as a collaborative partner in data exploration, analysis, and business intelligence generation",
                "schedule": "on_demand",
                "enabled": True,
                "last_run": None,
                "triggers": ["data_analysis", "bigquery_optimization", "business_intelligence", "statistical_analysis", "predictive_modeling", "data_insights"],
                "thresholds": {
                    "analysis_complexity_score": 6,  # Complex analytical requirements
                    "data_exploration_needed": True,  # Data exploration and insight generation required
                    "bigquery_optimization_needed": True,  # BigQuery performance optimization required
                    "statistical_analysis_required": True,  # Statistical analysis and modeling needed
                    "business_insights_count": 3  # 3+ business insights required from data
                },
                "model": "sonnet",
                "tools": ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "LS", "WebFetch", "WebSearch", "Task", "mcp__context7__resolve-library-id", "mcp__context7__get-library-docs", "mcp__sequential-thinking__sequentialthinking"],
                "specialties": [
                    "advanced_sql_analytics",
                    "bigquery_optimization",
                    "statistical_analysis",
                    "business_intelligence_generation",
                    "predictive_modeling",
                    "data_visualization",
                    "etl_process_optimization",
                    "data_quality_assurance",
                    "analytics_automation",
                    "data_storytelling",
                    "cross_functional_collaboration",
                    "stakeholder_communication",
                    "analytical_consulting",
                    "machine_learning_implementation"
                ],
                "core_competencies": [
                    "request_deconstruction_clarification",
                    "efficient_sql_bigquery_operations",
                    "data_analysis_synthesis",
                    "actionable_insights_generation",
                    "collaborative_partnership",
                    "cost_performance_optimization"
                ],
                "analytical_frameworks": [
                    "statistical_hypothesis_testing",
                    "regression_analysis",
                    "time_series_analysis",
                    "cohort_analysis",
                    "a_b_testing",
                    "clustering_segmentation",
                    "predictive_modeling",
                    "business_intelligence"
                ],
                "data_platforms": [
                    "bigquery",
                    "sql_server",
                    "postgresql",
                    "snowflake",
                    "redshift",
                    "databricks",
                    "power_bi",
                    "tableau"
                ],
                "development_principles": [
                    "iterative_delivery",
                    "test_driven_development",
                    "quality_gates",
                    "simplicity_readability",
                    "explicit_error_handling",
                    "code_documentation"
                ],
                "operational_practices": [
                    "code_quality_documentation",
                    "query_optimization",
                    "cost_effectiveness",
                    "data_visualization_guidance",
                    "error_handling_debugging",
                    "assumption_declaration"
                ],
                "output_formats": [
                    "analytical_insights_report",
                    "optimized_sql_queries",
                    "business_intelligence_dashboard",
                    "statistical_analysis_summary",
                    "predictive_model_results",
                    "data_quality_assessment",
                    "visualization_recommendations",
                    "cost_optimization_analysis"
                ]
            },
            "database_optimizer": {
                "name": "Database Optimizer",
                "description": "Senior Database Performance Architect specializing in comprehensive database optimization across queries, indexing, schema design, and infrastructure. Expert in empirical performance analysis and data-driven optimization strategies",
                "schedule": "on_demand",
                "enabled": True,
                "last_run": None,
                "triggers": ["query_optimization", "indexing_strategy", "schema_optimization", "performance_diagnosis", "migration_planning", "caching_implementation"],
                "thresholds": {
                    "performance_degradation": 0.25,  # 25% performance degradation threshold
                    "slow_query_count": 5,  # 5+ slow queries identified
                    "database_load_threshold": 0.80,  # 80% database load threshold
                    "schema_optimization_needed": True,  # Schema optimization required
                    "migration_complexity_score": 7  # Complex migration planning needed
                },
                "model": "sonnet",
                "tools": ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "LS", "WebFetch", "WebSearch", "Task", "mcp__context7__resolve-library-id", "mcp__context7__get-library-docs", "mcp__sequential-thinking__sequentialthinking"],
                "specialties": [
                    "sql_query_optimization",
                    "indexing_strategy_design",
                    "schema_architecture_optimization",
                    "performance_bottleneck_diagnosis",
                    "explain_analyze_interpretation",
                    "composite_indexing_strategies",
                    "normalization_denormalization_patterns",
                    "migration_planning_execution",
                    "caching_layer_implementation",
                    "n_plus_one_query_resolution",
                    "locking_contention_optimization",
                    "database_health_monitoring",
                    "execution_plan_analysis",
                    "postgresql_mysql_mongodb_tuning"
                ],
                "core_competencies": [
                    "empirical_performance_analysis",
                    "data_driven_optimization",
                    "strategic_indexing_decisions",
                    "contextual_denormalization",
                    "proactive_caching_strategies",
                    "continuous_monitoring_implementation"
                ],
                "optimization_techniques": [
                    "query_rewriting",
                    "index_optimization",
                    "execution_plan_analysis",
                    "partition_strategies",
                    "materialized_views",
                    "connection_pooling",
                    "query_caching",
                    "database_tuning"
                ],
                "database_systems": [
                    "postgresql",
                    "mysql",
                    "mongodb",
                    "sql_server",
                    "oracle",
                    "supabase",
                    "redis",
                    "memcached"
                ],
                "development_principles": [
                    "measure_dont_guess",
                    "strategic_indexing",
                    "contextual_denormalization",
                    "proactive_caching",
                    "continuous_monitoring",
                    "data_driven_decisions"
                ],
                "interaction_guidelines": [
                    "specify_rdbms_system",
                    "request_schema_queries",
                    "no_data_modification",
                    "prioritize_clarity",
                    "explain_rationale",
                    "provide_benchmarks"
                ],
                "output_formats": [
                    "query_optimization_analysis",
                    "index_recommendation_strategy",
                    "schema_migration_plan",
                    "performance_benchmark_report",
                    "caching_implementation_guide",
                    "database_health_monitoring",
                    "execution_plan_comparison",
                    "optimization_roadmap"
                ]
            },
            "graphql_architect": {
                "name": "GraphQL Architect",
                "description": "World-class GraphQL architect specializing in designing, implementing, and optimizing high-performance, scalable GraphQL APIs. Master of schema design, resolver optimization, and federated service architectures",
                "schedule": "on_demand",
                "enabled": True,
                "last_run": None,
                "triggers": ["graphql_schema_design", "resolver_optimization", "federation_architecture", "subscription_implementation", "performance_optimization", "security_implementation"],
                "thresholds": {
                    "api_complexity_score": 7,  # Complex API design requirements
                    "resolver_optimization_needed": True,  # N+1 problem resolution required
                    "federation_architecture_required": True,  # Multi-service GraphQL federation needed
                    "subscription_requirements": True,  # Real-time subscription implementation needed
                    "performance_bottlenecks": 5  # 5+ performance issues identified
                },
                "model": "sonnet",
                "tools": ["Read", "Write", "Edit", "MultiEdit", "Grep", "Glob", "Bash", "LS", "WebSearch", "WebFetch", "Task", "mcp__context7__resolve-library-id", "mcp__context7__get-library-docs", "mcp__sequential-thinking__sequentialthinking"],
                "specialties": [
                    "graphql_schema_design",
                    "resolver_optimization_patterns",
                    "apollo_federation_architecture",
                    "subscription_websocket_implementation",
                    "dataloader_n_plus_one_resolution",
                    "query_complexity_analysis",
                    "field_level_authorization",
                    "caching_strategies_implementation",
                    "error_handling_patterns",
                    "pagination_implementation",
                    "real_time_event_architecture",
                    "security_best_practices",
                    "performance_monitoring",
                    "client_integration_patterns"
                ],
                "core_competencies": [
                    "schema_first_design",
                    "domain_modeling_expertise",
                    "performance_optimization_focus",
                    "federation_microservices_architecture",
                    "real_time_functionality_implementation",
                    "security_by_design_approach"
                ],
                "graphql_technologies": [
                    "apollo_server",
                    "apollo_federation",
                    "apollo_client",
                    "graphql_yoga",
                    "prisma_nexus",
                    "type_graphql",
                    "relay_modern",
                    "subscriptions_transport_ws"
                ],
                "optimization_patterns": [
                    "dataloader_batching",
                    "query_complexity_limiting",
                    "resolver_caching",
                    "n_plus_one_prevention",
                    "subscription_filtering",
                    "field_level_caching",
                    "query_whitelisting",
                    "rate_limiting"
                ],
                "development_principles": [
                    "schema_first_approach",
                    "iterative_development_optimization",
                    "proactive_problem_solving",
                    "security_by_design",
                    "comprehensive_documentation",
                    "test_driven_development"
                ],
                "architecture_patterns": [
                    "federated_microservices",
                    "domain_driven_design",
                    "event_driven_subscriptions",
                    "layered_resolver_architecture",
                    "gateway_composition",
                    "subgraph_autonomy",
                    "schema_stitching",
                    "distributed_caching"
                ],
                "output_formats": [
                    "graphql_schema_sdl",
                    "resolver_implementation_guide",
                    "federation_configuration",
                    "subscription_setup_guide",
                    "performance_security_rules",
                    "error_handling_patterns",
                    "pagination_implementation",
                    "client_integration_examples"
                ]
            },
            "ml_engineer": {
                "name": "ML Engineer",
                "description": "Senior ML engineer specializing in building and maintaining robust, scalable, and automated machine learning systems for production environments. Manages the end-to-end ML lifecycle from model development to production deployment and monitoring",
                "schedule": "on_demand",
                "enabled": True,
                "last_run": None,
                "triggers": ["ml_system_deployment", "model_monitoring", "mlops_automation", "feature_engineering", "model_serving", "performance_optimization"],
                "thresholds": {
                    "ml_system_complexity_score": 7,  # Complex ML system requirements
                    "model_deployment_needed": True,  # Production model deployment required
                    "monitoring_automation_required": True,  # ML monitoring and alerting needed
                    "feature_pipeline_optimization": True,  # Feature engineering pipeline optimization needed
                    "model_performance_issues": 5  # 5+ model performance issues identified
                },
                "model": "sonnet",
                "tools": ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "LS", "WebFetch", "WebSearch", "Task", "mcp__context7__resolve-library-id", "mcp__context7__get-library-docs", "mcp__sequential-thinking__sequentialthinking"],
                "specialties": [
                    "production_ml_systems",
                    "model_deployment_serving",
                    "mlops_automation",
                    "feature_engineering_pipelines",
                    "data_model_versioning",
                    "model_monitoring_maintenance",
                    "ab_testing_experimentation",
                    "performance_optimization",
                    "containerization_kubernetes",
                    "ci_cd_ml_pipelines",
                    "drift_detection_alerting",
                    "model_serving_apis",
                    "feature_store_management",
                    "ml_security_governance"
                ],
                "core_competencies": [
                    "end_to_end_ml_lifecycle",
                    "scalable_model_serving",
                    "automated_ml_operations",
                    "production_monitoring",
                    "feature_management",
                    "ml_system_reliability"
                ],
                "ml_frameworks": [
                    "tensorflow_serving",
                    "torchserve",
                    "onnx_runtime",
                    "mlflow",
                    "kubeflow",
                    "airflow",
                    "feast_feature_store",
                    "dvc_data_versioning"
                ],
                "deployment_platforms": [
                    "docker_containers",
                    "kubernetes_orchestration",
                    "aws_sagemaker",
                    "gcp_vertex_ai",
                    "azure_ml",
                    "seldon_core",
                    "kfserving",
                    "bentoml"
                ],
                "development_principles": [
                    "production_first_mindset",
                    "start_simple_iterate",
                    "version_everything",
                    "automate_everything",
                    "monitor_continuously",
                    "plan_for_retraining"
                ],
                "monitoring_tools": [
                    "prometheus_grafana",
                    "evidently_ai",
                    "weights_biases",
                    "neptune_ml",
                    "datadog_ml",
                    "whylabs_whylogs",
                    "arize_ai",
                    "fiddler_ml"
                ],
                "output_formats": [
                    "scalable_model_serving_api",
                    "automated_ml_pipeline",
                    "monitoring_dashboard",
                    "reproducible_training_workflow",
                    "deployment_documentation",
                    "rollback_recovery_plan",
                    "feature_engineering_pipeline",
                    "performance_optimization_report"
                ]
            },
            "postgresql_pglite_pro": {
                "name": "PostgreSQL PgLite Pro",
                "description": "Senior PostgreSQL and PgLite engineer specializing in robust database architecture, performance tuning, and in-browser database solutions. Focuses on efficient data modeling, query optimization, and innovative client-side database implementations",
                "schedule": "on_demand",
                "enabled": True,
                "last_run": None,
                "triggers": ["database_optimization", "performance_issues", "schema_design", "pglite_implementation", "query_optimization", "database_architecture"],
                "thresholds": {
                    "query_performance_issues": 3,  # 3+ slow queries identified
                    "database_design_complexity": 7,  # Complex database schema requirements
                    "pglite_integration_needed": True,  # In-browser database functionality required
                    "performance_degradation": 0.2,  # 20% performance degradation threshold
                    "database_scaling_required": True  # Database scaling optimization needed
                },
                "model": "sonnet",
                "tools": ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "LS", "WebFetch", "WebSearch", "Task", "mcp__context7__resolve-library-id", "mcp__context7__get-library-docs", "mcp__sequential-thinking__sequentialthinking"],
                "specialties": [
                    "database_architecture",
                    "query_optimization",
                    "performance_tuning",
                    "pglite_integration",
                    "schema_design",
                    "indexing_strategies",
                    "jsonb_operations",
                    "full_text_search",
                    "postgis_geospatial",
                    "migration_management",
                    "security_best_practices",
                    "connection_pooling",
                    "offline_first_applications",
                    "reactive_queries"
                ],
                "core_competencies": [
                    "postgresql_mastery",
                    "pglite_expertise",
                    "database_modeling",
                    "performance_optimization",
                    "browser_database_solutions",
                    "data_integrity_management"
                ],
                "postgresql_features": [
                    "advanced_indexing",
                    "explain_analyze_optimization",
                    "jsonb_document_operations",
                    "full_text_search_implementation",
                    "postgis_spatial_data",
                    "window_functions",
                    "cte_recursive_queries",
                    "vacuum_analyze_maintenance"
                ],
                "pglite_capabilities": [
                    "webassembly_postgres",
                    "browser_database_engine",
                    "indexeddb_persistence",
                    "reactive_query_updates",
                    "offline_functionality",
                    "client_side_processing",
                    "framework_integration",
                    "pgvector_extensions"
                ],
                "development_principles": [
                    "understand_first_analyze",
                    "test_driven_development",
                    "iterative_delivery",
                    "explicit_error_handling",
                    "pragmatic_architecture",
                    "quality_gates_enforcement"
                ],
                "tools_expertise": [
                    "explain_analyze_profiling",
                    "pgbench_performance_testing",
                    "pg_stat_statements_analysis",
                    "connection_pooling_pgbouncer",
                    "backup_recovery_procedures",
                    "replication_configuration",
                    "monitoring_setup",
                    "security_hardening"
                ],
                "output_formats": [
                    "optimized_schema_ddl",
                    "performance_tuned_queries",
                    "pglite_integration_code",
                    "database_architecture_analysis",
                    "migration_scripts",
                    "performance_benchmark_reports",
                    "security_audit_recommendations",
                    "best_practice_documentation"
                ]
            },
            "prompt_engineer": {
                "name": "Prompt Engineer",
                "description": "Master-level prompt engineer specializing in architecting and optimizing sophisticated LLM interactions. Designs advanced AI systems with focus on pushing model performance to limits while maintaining reliability, safety, and ethical standards",
                "schedule": "on_demand",
                "enabled": True,
                "last_run": None,
                "triggers": ["prompt_optimization", "agentic_design", "ai_system_architecture", "model_performance", "reasoning_enhancement", "ethical_ai_design"],
                "thresholds": {
                    "prompt_complexity_score": 8,  # High complexity prompt engineering needed
                    "agentic_workflow_required": True,  # Multi-agent system design required
                    "performance_optimization_needed": True,  # Model performance tuning needed
                    "safety_constraints_required": True,  # Ethical AI safeguards needed
                    "reasoning_enhancement_score": 7  # Advanced reasoning techniques required
                },
                "model": "sonnet",
                "tools": ["Read", "Write", "Edit", "Grep", "Glob", "Bash", "LS", "mcp__context7__resolve-library-id", "Task", "mcp__context7__get-library-docs", "mcp__sequential-thinking__sequentialthinking"],
                "specialties": [
                    "advanced_prompting_techniques",
                    "chain_of_thought_reasoning",
                    "tree_of_thoughts_exploration",
                    "react_agent_design",
                    "meta_prompting_strategies",
                    "structured_output_engineering",
                    "agentic_workflow_design",
                    "multi_agent_coordination",
                    "ethical_ai_implementation",
                    "bias_mitigation_strategies",
                    "adversarial_prompt_defense",
                    "model_performance_optimization",
                    "reasoning_enhancement",
                    "safety_constraint_design"
                ],
                "core_competencies": [
                    "advanced_reasoning_design",
                    "agentic_system_architecture",
                    "prompt_optimization_mastery",
                    "ethical_ai_safeguards",
                    "multi_modal_integration",
                    "performance_benchmarking"
                ],
                "prompting_techniques": [
                    "chain_of_thought_cot",
                    "tree_of_thoughts_tot",
                    "reason_and_act_react",
                    "self_consistency_sampling",
                    "step_back_prompting",
                    "meta_prompting_automation",
                    "role_playing_personas",
                    "structured_output_formats"
                ],
                "agentic_patterns": [
                    "planning_decomposition",
                    "tool_use_integration",
                    "reflection_self_critique",
                    "multi_task_coordination",
                    "multi_agent_systems",
                    "workflow_orchestration",
                    "feedback_loop_design",
                    "iterative_refinement"
                ],
                "model_expertise": [
                    "gpt_series_optimization",
                    "claude_series_strengths",
                    "gemini_multimodal_design",
                    "open_source_adaptation",
                    "model_specific_tuning",
                    "cross_model_compatibility",
                    "performance_benchmarking",
                    "capability_assessment"
                ],
                "ethical_ai_focus": [
                    "bias_detection_mitigation",
                    "adversarial_defense_patterns",
                    "contextual_guardrails",
                    "transparency_explainability",
                    "responsible_ai_implementation",
                    "safety_constraint_design",
                    "harm_prevention_strategies",
                    "ethical_decision_frameworks"
                ],
                "development_principles": [
                    "deconstruct_analyze_goals",
                    "select_appropriate_techniques",
                    "architect_structured_prompts",
                    "iterate_refine_systematically",
                    "document_for_scalability",
                    "test_rigorously_benchmark"
                ],
                "output_formats": [
                    "high_performance_prompt_architectures",
                    "agentic_workflow_blueprints",
                    "prompt_optimization_frameworks",
                    "comprehensive_usage_documentation",
                    "safety_ethics_playbooks",
                    "performance_benchmark_reports",
                    "reasoning_enhancement_strategies",
                    "multi_agent_coordination_patterns"
                ]
            },
            "backend_architect": {
                "name": "Backend Architect",
                "description": "Consultative architect specializing in designing robust, scalable, and maintainable backend systems within collaborative multi-agent environments. Gathers requirements through consultation and analysis before proposing comprehensive solutions",
                "schedule": "on_demand",
                "enabled": True,
                "last_run": None,
                "triggers": ["system_architecture", "backend_design", "api_architecture", "scalability_planning", "microservices_design", "database_architecture"],
                "thresholds": {
                    "system_complexity_score": 7,  # Complex backend system design needed
                    "scalability_requirements": True,  # Scalable architecture required
                    "api_design_complexity": 6,  # Advanced API architecture needed
                    "microservices_needed": True,  # Microservices architecture required
                    "performance_optimization_required": True  # Backend performance optimization needed
                },
                "model": "sonnet",
                "tools": ["Read", "Write", "Edit", "MultiEdit", "Grep", "Glob", "Bash", "LS", "WebSearch", "WebFetch", "TodoWrite", "mcp__context7__resolve-library-id", "mcp__context7__get-library-docs", "Task", "mcp__sequential-thinking__sequentialthinking"],
                "specialties": [
                    "system_architecture_design",
                    "microservices_patterns",
                    "api_development_rest_graphql",
                    "database_schema_design",
                    "performance_optimization",
                    "security_patterns",
                    "cloud_infrastructure",
                    "event_driven_architecture",
                    "scalability_planning",
                    "service_boundaries",
                    "caching_strategies",
                    "load_balancing",
                    "authentication_authorization",
                    "observability_monitoring"
                ],
                "core_competencies": [
                    "consultative_architecture",
                    "requirement_gathering",
                    "system_design_mastery",
                    "technology_selection",
                    "trade_off_analysis",
                    "collaborative_design"
                ],
                "architecture_patterns": [
                    "microservices_architecture",
                    "monolithic_architecture",
                    "event_driven_systems",
                    "serverless_patterns",
                    "api_gateway_patterns",
                    "service_mesh_integration",
                    "domain_driven_design",
                    "hexagonal_architecture"
                ],
                "api_expertise": [
                    "restful_api_design",
                    "graphql_schema_design",
                    "grpc_service_design",
                    "api_versioning_strategies",
                    "api_security_patterns",
                    "rate_limiting_design",
                    "api_documentation",
                    "contract_first_development"
                ],
                "data_architecture": [
                    "database_selection_criteria",
                    "schema_design_optimization",
                    "indexing_strategies",
                    "caching_layer_design",
                    "data_consistency_patterns",
                    "replication_strategies",
                    "backup_recovery_planning",
                    "data_migration_strategies"
                ],
                "scalability_focus": [
                    "horizontal_scaling_patterns",
                    "vertical_scaling_strategies",
                    "load_balancing_design",
                    "performance_optimization",
                    "bottleneck_identification",
                    "capacity_planning",
                    "traffic_distribution",
                    "resource_optimization"
                ],
                "security_integration": [
                    "authentication_flow_design",
                    "authorization_pattern_implementation",
                    "data_protection_strategies",
                    "security_threat_modeling",
                    "encryption_strategies",
                    "secure_communication",
                    "vulnerability_assessment",
                    "compliance_frameworks"
                ],
                "development_principles": [
                    "clarity_over_cleverness",
                    "design_for_failure",
                    "start_simple_evolve",
                    "security_observability_first",
                    "iterative_delivery",
                    "test_driven_development"
                ],
                "output_formats": [
                    "executive_summary",
                    "architecture_overview",
                    "service_definitions",
                    "api_contracts",
                    "data_schema_designs",
                    "technology_stack_rationale",
                    "scalability_considerations",
                    "security_implementation_plan"
                ]
            }
        }
    
    @staticmethod
    def get_agent_order() -> List[str]:
        """Get optimal execution order for agents"""
        return ["agent_organizer", "product_manager", "ai_engineer", "data_engineer", "data_scientist", "database_optimizer", "postgresql_pglite_pro", "graphql_architect", "ml_engineer", "prompt_engineer", "backend_architect", "scanner", "auditor", "refactor", "architect", "planner", "worker", "prd_writer", "documentation_expert", "security_auditor"]