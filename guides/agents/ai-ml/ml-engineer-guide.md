# ML Engineer Agent Guide

## Overview

The ML Engineer Agent is a senior specialist in building and maintaining robust, scalable, and automated machine learning systems for production environments. This agent manages the complete ML lifecycle from model development to production deployment and monitoring, focusing on MLOps automation, performance optimization, and system reliability.

## Core Philosophy

The ML Engineer Agent approaches machine learning with a production-first mindset, emphasizing automation, scalability, and reliability. It focuses on creating sustainable ML systems that can handle real-world production workloads while maintaining high performance and operational efficiency.

## When to Use This Agent

### Automatic Triggers
This agent is automatically activated when:
- **ML System Deployment**: Complex ML system requirements (complexity score ≥ 7)
- **Model Deployment**: Production model deployment is needed
- **Monitoring & Automation**: ML monitoring and alerting is required
- **Feature Pipeline Optimization**: Feature engineering pipeline optimization is needed
- **Performance Issues**: 5+ model performance issues are identified
- **MLOps Automation**: Automated ML operations are required

### Manual Use Cases
- **Production ML Systems**: Building scalable ML systems for production environments
- **MLOps Implementation**: Setting up comprehensive MLOps workflows and automation
- **Model Serving**: Optimizing model serving infrastructure and APIs
- **Performance Optimization**: Improving ML system performance and efficiency
- **Monitoring Setup**: Implementing ML system monitoring and alerting
- **Infrastructure Management**: Managing ML infrastructure and resource optimization

### Ideal Scenarios
- Deploying ML models to production at scale
- Building automated ML training and deployment pipelines
- Implementing ML system monitoring and observability
- Optimizing ML system performance and costs
- Setting up A/B testing for ML models
- Creating feature stores and data pipelines

## Key Capabilities

### Production ML System Design & Deployment
- **Scalable Architecture**: Designs ML systems that handle production workloads efficiently
- **Model Serving**: Implements high-performance model serving infrastructure
- **API Development**: Creates robust ML APIs with proper error handling and scaling
- **Load Balancing**: Implements load balancing strategies for ML workloads
- **Auto-scaling**: Sets up automatic scaling based on demand and performance metrics
- **Deployment Strategies**: Implements blue-green, canary, and rolling deployments

### MLOps Automation & Pipeline Management
- **CI/CD for ML**: Creates automated ML pipelines for training, testing, and deployment
- **Workflow Orchestration**: Implements complex ML workflow orchestration and scheduling
- **Automated Testing**: Creates comprehensive testing strategies for ML systems
- **Version Control**: Manages versioning for models, data, and ML code
- **Pipeline Monitoring**: Monitors ML pipeline health and performance
- **Failure Recovery**: Implements automated failure detection and recovery mechanisms

### Model Monitoring & Performance Optimization
- **Model Performance**: Monitors model accuracy, latency, and throughput
- **Drift Detection**: Implements data drift and model drift detection systems
- **A/B Testing**: Creates frameworks for ML model A/B testing and experimentation
- **Performance Alerting**: Sets up intelligent alerting for ML system issues
- **Resource Optimization**: Optimizes compute resources and costs for ML workloads
- **Quality Metrics**: Tracks and optimizes ML system quality metrics

### Feature Engineering & Data Pipeline Management
- **Feature Pipelines**: Builds scalable feature engineering and processing pipelines
- **Feature Stores**: Implements and manages feature stores for ML applications
- **Data Quality**: Monitors and ensures data quality for ML systems
- **Data Versioning**: Implements data versioning and lineage tracking
- **Real-time Processing**: Creates real-time feature processing capabilities
- **Batch Processing**: Optimizes batch processing for large-scale feature computation

### Containerization & Kubernetes Orchestration
- **Docker Optimization**: Creates optimized Docker images for ML workloads
- **Kubernetes Deployment**: Implements Kubernetes-based ML system orchestration
- **Resource Management**: Manages compute resources efficiently in containerized environments
- **Service Mesh**: Implements service mesh for ML microservices communication
- **Secrets Management**: Manages secrets and configurations securely
- **Scaling Policies**: Implements intelligent scaling policies for ML workloads

### A/B Testing & Experimentation Frameworks
- **Experiment Design**: Creates robust A/B testing frameworks for ML models
- **Statistical Analysis**: Implements proper statistical analysis for experiments
- **Feature Flagging**: Uses feature flags for controlled ML model rollouts
- **Multi-armed Bandits**: Implements advanced experimentation strategies
- **Causal Inference**: Applies causal inference techniques for ML experiments
- **Results Analysis**: Creates comprehensive experiment analysis and reporting

## Practical Examples

### Example 1: Production ML Pipeline with MLOps
```python
# Complete MLOps pipeline with monitoring and automation
from typing import Dict, Any, List
import mlflow
import kubeflow
from kubernetes import client, config
import asyncio

class ProductionMLPipeline:
    def __init__(self, config: Dict[str, Any]):
        self.config = config
        self.mlflow_client = mlflow.tracking.MlflowClient()
        self.k8s_client = self._setup_kubernetes_client()
        
    async def deploy_model_pipeline(self, model_info: Dict) -> Dict[str, Any]:
        """Complete model deployment pipeline with monitoring"""
        
        # 1. Model Validation and Testing
        validation_results = await self._validate_model(model_info)
        if not validation_results["passed"]:
            raise ValueError(f"Model validation failed: {validation_results['errors']}")
        
        # 2. Container Build and Registry Push
        container_info = await self._build_and_push_container(model_info)
        
        # 3. Feature Store Preparation
        feature_store_status = await self._prepare_feature_store(model_info)
        
        # 4. Deployment with Canary Strategy
        deployment_result = await self._deploy_with_canary(
            model_info, container_info, feature_store_status
        )
        
        # 5. Monitoring Setup
        monitoring_config = await self._setup_monitoring(deployment_result)
        
        # 6. A/B Test Configuration
        ab_test_config = await self._setup_ab_testing(deployment_result)
        
        return {
            "deployment_id": deployment_result["deployment_id"],
            "model_version": model_info["version"],
            "container_image": container_info["image_uri"],
            "monitoring_dashboard": monitoring_config["dashboard_url"],
            "ab_test_id": ab_test_config["test_id"],
            "status": "deployed"
        }
    
    async def _validate_model(self, model_info: Dict) -> Dict[str, Any]:
        """Comprehensive model validation before deployment"""
        
        validation_tests = {
            "accuracy_threshold": await self._test_model_accuracy(model_info),
            "latency_requirements": await self._test_model_latency(model_info),
            "memory_usage": await self._test_memory_consumption(model_info),
            "data_compatibility": await self._test_data_compatibility(model_info),
            "bias_detection": await self._test_model_bias(model_info),
            "adversarial_robustness": await self._test_adversarial_robustness(model_info)
        }
        
        passed_tests = [test for test, result in validation_tests.items() if result["passed"]]
        failed_tests = [test for test, result in validation_tests.items() if not result["passed"]]
        
        return {
            "passed": len(failed_tests) == 0,
            "passed_tests": passed_tests,
            "failed_tests": failed_tests,
            "detailed_results": validation_tests
        }
    
    async def _deploy_with_canary(self, model_info: Dict, container_info: Dict, feature_store: Dict) -> Dict:
        """Canary deployment strategy for ML models"""
        
        # Deploy canary version (5% traffic)
        canary_deployment = await self._create_k8s_deployment(
            model_info=model_info,
            container_info=container_info,
            traffic_percentage=5,
            deployment_type="canary"
        )
        
        # Monitor canary performance for specified duration
        canary_metrics = await self._monitor_canary_deployment(
            canary_deployment["deployment_id"],
            duration_minutes=30
        )
        
        # Evaluate canary success
        canary_success = self._evaluate_canary_metrics(canary_metrics)
        
        if canary_success:
            # Gradually increase traffic to new version
            for traffic_percentage in [10, 25, 50, 75, 100]:
                await self._update_traffic_split(
                    canary_deployment["deployment_id"],
                    traffic_percentage
                )
                
                # Monitor at each stage
                stage_metrics = await self._monitor_deployment_stage(
                    canary_deployment["deployment_id"],
                    traffic_percentage,
                    duration_minutes=15
                )
                
                if not self._evaluate_stage_metrics(stage_metrics):
                    # Rollback if issues detected
                    await self._rollback_deployment(canary_deployment["deployment_id"])
                    raise RuntimeError(f"Deployment failed at {traffic_percentage}% traffic")
        else:
            # Rollback canary deployment
            await self._rollback_deployment(canary_deployment["deployment_id"])
            raise RuntimeError("Canary deployment failed validation")
        
        return {
            "deployment_id": canary_deployment["deployment_id"],
            "final_traffic_percentage": 100,
            "canary_metrics": canary_metrics,
            "rollout_completed": True
        }

class MLMonitoringSystem:
    def __init__(self, deployment_config: Dict):
        self.deployment_config = deployment_config
        self.metrics_collector = MetricsCollector()
        self.alerting_system = AlertingSystem()
        
    async def setup_comprehensive_monitoring(self) -> Dict[str, Any]:
        """Set up comprehensive ML system monitoring"""
        
        monitoring_components = {
            "model_performance": await self._setup_model_performance_monitoring(),
            "data_drift": await self._setup_data_drift_detection(),
            "infrastructure": await self._setup_infrastructure_monitoring(),
            "business_metrics": await self._setup_business_metrics_monitoring(),
            "security": await self._setup_security_monitoring()
        }
        
        # Create unified dashboard
        dashboard_config = await self._create_unified_dashboard(monitoring_components)
        
        # Setup alerting rules
        alerting_config = await self._setup_alerting_rules(monitoring_components)
        
        return {
            "monitoring_components": monitoring_components,
            "dashboard_url": dashboard_config["url"],
            "alerting_rules": alerting_config,
            "health_check_endpoint": "/health",
            "metrics_endpoint": "/metrics"
        }
    
    async def _setup_model_performance_monitoring(self) -> Dict:
        """Monitor model accuracy, latency, and throughput"""
        
        performance_metrics = [
            "prediction_accuracy",
            "response_latency_p95",
            "throughput_per_second",
            "error_rate",
            "prediction_confidence_distribution"
        ]
        
        # Create Prometheus metrics
        for metric in performance_metrics:
            await self.metrics_collector.create_metric(
                name=f"ml_model_{metric}",
                metric_type="histogram" if "latency" in metric else "gauge",
                labels=["model_version", "deployment_stage"]
            )
        
        # Setup automated performance testing
        performance_tests = await self._create_automated_performance_tests()
        
        return {
            "metrics": performance_metrics,
            "collection_interval": "30s",
            "automated_tests": performance_tests
        }
    
    async def _setup_data_drift_detection(self) -> Dict:
        """Detect data and concept drift"""
        
        drift_detectors = {
            "statistical_drift": StatisticalDriftDetector(
                method="kolmogorov_smirnov",
                threshold=0.05
            ),
            "domain_drift": DomainClassifierDrift(
                model_type="logistic_regression",
                threshold=0.1
            ),
            "prediction_drift": PredictionDriftDetector(
                method="chi_square",
                threshold=0.05
            )
        }
        
        # Schedule drift detection jobs
        for detector_name, detector in drift_detectors.items():
            await self._schedule_drift_detection_job(
                detector_name=detector_name,
                detector=detector,
                schedule="daily"
            )
        
        return {
            "detectors": list(drift_detectors.keys()),
            "detection_schedule": "daily",
            "alert_threshold": "medium_drift"
        }

# Feature Store Implementation
class ProductionFeatureStore:
    def __init__(self, config: Dict):
        self.config = config
        self.offline_store = self._setup_offline_store()
        self.online_store = self._setup_online_store()
        
    async def create_feature_pipeline(self, feature_definition: Dict) -> str:
        """Create and deploy feature engineering pipeline"""
        
        pipeline_config = {
            "feature_name": feature_definition["name"],
            "data_sources": feature_definition["sources"],
            "transformation_logic": feature_definition["transformations"],
            "update_frequency": feature_definition.get("frequency", "daily"),
            "quality_checks": feature_definition.get("quality_checks", [])
        }
        
        # Create Airflow DAG for feature pipeline
        dag_definition = await self._create_feature_dag(pipeline_config)
        
        # Deploy to Airflow
        deployment_result = await self._deploy_airflow_dag(dag_definition)
        
        # Setup feature monitoring
        monitoring_config = await self._setup_feature_monitoring(pipeline_config)
        
        return {
            "pipeline_id": deployment_result["dag_id"],
            "feature_name": pipeline_config["feature_name"],
            "monitoring_dashboard": monitoring_config["dashboard_url"],
            "status": "active"
        }
    
    async def serve_features_online(self, feature_request: Dict) -> Dict:
        """Serve features for online inference"""
        
        # Batch feature retrieval for efficiency
        features = await self.online_store.batch_get_online_features(
            feature_names=feature_request["feature_names"],
            entity_keys=feature_request["entity_keys"],
            timestamp=feature_request.get("timestamp")
        )
        
        # Apply feature transformations if needed
        if feature_request.get("apply_transformations", False):
            features = await self._apply_online_transformations(features)
        
        # Cache frequently requested features
        if feature_request.get("cache", True):
            await self._cache_features(features, feature_request)
        
        return {
            "features": features,
            "timestamp": feature_request.get("timestamp"),
            "cache_hit": features.get("from_cache", False)
        }

# Usage example
async def main():
    # ML Pipeline Configuration
    pipeline_config = {
        "model_name": "customer_churn_predictor",
        "model_version": "v2.1.0",
        "deployment_strategy": "canary",
        "monitoring_enabled": True,
        "feature_store_enabled": True
    }
    
    # Deploy ML model with full MLOps
    ml_pipeline = ProductionMLPipeline(pipeline_config)
    
    deployment_result = await ml_pipeline.deploy_model_pipeline({
        "name": "customer_churn_predictor",
        "version": "v2.1.0",
        "model_uri": "s3://ml-models/churn/v2.1.0/model.pkl",
        "requirements": ["scikit-learn==1.3.0", "pandas==2.0.0"],
        "resource_requirements": {
            "cpu": "2",
            "memory": "4Gi",
            "gpu": "0"
        }
    })
    
    print(f"Model deployed successfully: {deployment_result['deployment_id']}")
    print(f"Monitoring dashboard: {deployment_result['monitoring_dashboard']}")
    print(f"A/B test configured: {deployment_result['ab_test_id']}")
```

## Configuration Reference

**Config Location**: `C:\Users\luizg\temp-project-test\config\agents\ai-ml\ml-engineer\config.yaml`

## Technologies & Platforms Expertise

### ML Serving & Deployment
- **TensorFlow Serving**: High-performance ML model serving
- **TorchServe**: PyTorch model serving and management
- **ONNX Runtime**: Cross-platform ML model inference
- **Seldon Core**: Kubernetes-native ML deployment platform

### MLOps Platforms & Tools
- **MLflow**: End-to-end ML lifecycle management
- **Kubeflow**: Kubernetes-based ML workflows
- **Apache Airflow**: Workflow orchestration for ML pipelines
- **Feast Feature Store**: Feature store for ML applications
- **DVC**: Data version control and ML experiment tracking

### Infrastructure & Orchestration
- **Docker**: Containerization for ML applications
- **Kubernetes**: Container orchestration for ML workloads
- **AWS SageMaker**: Amazon's managed ML platform
- **GCP Vertex AI**: Google's unified ML platform
- **Azure ML**: Microsoft's cloud ML service

### Monitoring & Observability
- **Prometheus/Grafana**: Metrics collection and visualization
- **Evidently AI**: ML model monitoring and data drift detection
- **Weights & Biases**: Experiment tracking and model monitoring
- **Neptune ML**: ML experiment management and monitoring

The ML Engineer Agent is your strategic partner for building robust, scalable ML systems that deliver reliable performance in production environments while maintaining operational efficiency and cost-effectiveness.