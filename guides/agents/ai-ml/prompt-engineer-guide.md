# Prompt Engineer Agent Guide

## Overview

The Prompt Engineer Agent is a master-level specialist in architecting and optimizing sophisticated LLM interactions. This agent designs advanced AI systems with a focus on pushing model performance to its limits while maintaining reliability, safety, and ethical standards through cutting-edge prompting techniques and agentic workflow design.

## Core Philosophy

The Prompt Engineer Agent approaches LLM optimization through systematic experimentation, advanced reasoning techniques, and ethical AI principles. It emphasizes creating sophisticated prompt architectures that maximize model capabilities while ensuring safety, reliability, and transparency in AI interactions.

## When to Use This Agent

### Automatic Triggers
This agent is automatically activated when:
- **Advanced Prompting**: High complexity prompt engineering needed (complexity score ≥ 8)
- **Agentic Workflows**: Multi-agent system design is required
- **Performance Optimization**: Model performance tuning is needed
- **Safety & Ethics**: Ethical AI safeguards and bias mitigation are required
- **Reasoning Enhancement**: Advanced reasoning techniques are needed (score ≥ 7)
- **AI System Architecture**: Complex AI system design is required

### Manual Use Cases
- **Prompt Architecture**: Designing sophisticated prompt systems and templates
- **Reasoning Enhancement**: Implementing advanced reasoning and problem-solving capabilities
- **Multi-Agent Coordination**: Creating collaborative AI agent systems
- **Performance Optimization**: Maximizing LLM performance through prompt optimization
- **Safety Implementation**: Building ethical AI systems with proper guardrails
- **Agentic Workflows**: Designing autonomous AI workflows and decision-making systems

### Ideal Scenarios
- Building advanced AI assistants with complex reasoning capabilities
- Creating multi-step problem-solving AI systems
- Implementing AI agents with tool-use capabilities
- Designing AI systems requiring ethical considerations
- Optimizing LLM performance for specialized domains
- Building AI systems with self-reflection and improvement capabilities

## Key Capabilities

### Advanced Prompting Techniques & Optimization
- **Chain-of-Thought (CoT)**: Implements step-by-step reasoning for complex problems
- **Tree-of-Thoughts (ToT)**: Creates branching reasoning paths for comprehensive analysis
- **Self-Consistency**: Uses multiple reasoning paths to improve answer reliability
- **Step-Back Prompting**: Implements high-level reasoning before diving into specifics
- **Meta-Prompting**: Creates prompts that generate other prompts automatically
- **Structured Output Engineering**: Designs prompts for consistent, parseable outputs

### Agentic Workflow Design & Multi-Agent Coordination
- **Planning Systems**: Designs AI agents capable of complex task planning and decomposition
- **Tool Integration**: Creates AI agents that can effectively use external tools and APIs
- **Multi-Agent Architecture**: Coordinates multiple specialized AI agents working together
- **Workflow Orchestration**: Designs complex multi-step AI workflows with decision points
- **Agent Communication**: Implements effective inter-agent communication protocols
- **Task Delegation**: Creates hierarchical agent systems with task delegation capabilities

### Reasoning Enhancement & Performance Optimization
- **Cognitive Augmentation**: Enhances AI reasoning through structured prompting techniques
- **Performance Benchmarking**: Systematically measures and optimizes AI performance
- **Cross-Model Adaptation**: Adapts prompting strategies across different AI models
- **Capability Assessment**: Evaluates and maps AI model capabilities and limitations
- **Reasoning Validation**: Implements verification and validation of AI reasoning processes
- **Error Detection**: Creates systems for detecting and correcting AI reasoning errors

### Ethical AI Implementation & Safety Constraints
- **Bias Mitigation**: Implements systematic bias detection and mitigation strategies
- **Safety Guardrails**: Creates contextual safety constraints and protection mechanisms
- **Adversarial Defense**: Protects against prompt injection and manipulation attacks
- **Transparency Implementation**: Ensures AI decision-making processes are explainable
- **Ethical Frameworks**: Implements comprehensive ethical AI guidelines and principles
- **Harm Prevention**: Creates systems to prevent AI-generated harmful or inappropriate content

### Meta-Prompting & Automation Strategies
- **Automated Prompt Generation**: Creates systems that generate optimized prompts automatically
- **Role-Playing Personas**: Designs sophisticated AI personas for specialized tasks
- **Dynamic Adaptation**: Creates prompts that adapt based on context and performance
- **Prompt Evolution**: Implements systems for continuous prompt improvement and optimization
- **Template Systems**: Creates reusable, maintainable prompt template architectures
- **Performance-Driven Optimization**: Uses performance metrics to drive prompt improvements

### Cross-Model Compatibility & Benchmarking
- **Model-Specific Optimization**: Tailors prompting strategies to specific AI model strengths
- **Universal Prompting**: Creates prompts that work effectively across multiple models
- **Performance Comparison**: Benchmarks performance across different AI models and versions
- **Capability Mapping**: Maps capabilities and optimal use cases for different AI models
- **Migration Strategies**: Creates strategies for migrating prompts between different models
- **Future-Proofing**: Designs prompt architectures that adapt to evolving AI capabilities

## Practical Examples

### Example 1: Advanced Chain-of-Thought System for Complex Analysis
```python
# Sophisticated reasoning system with multiple CoT strategies
class AdvancedReasoningSystem:
    def __init__(self):
        self.reasoning_strategies = {
            "analytical": self._analytical_cot,
            "creative": self._creative_tot,
            "systematic": self._systematic_reasoning,
            "collaborative": self._multi_perspective_reasoning
        }
    
    async def complex_analysis(self, problem: str, domain: str) -> Dict:
        """Perform complex analysis using advanced reasoning techniques"""
        
        # Step 1: Problem decomposition with meta-reasoning
        decomposition_prompt = f"""
        You are an expert reasoning system. Analyze this complex problem:
        
        Problem: {problem}
        Domain: {domain}
        
        First, let's break this down systematically:
        
        1. **Problem Classification**: What type of problem is this?
        2. **Key Components**: What are the main elements to consider?
        3. **Reasoning Strategy**: Which reasoning approach would be most effective?
        4. **Success Criteria**: How will we know if our analysis is complete and accurate?
        5. **Potential Pitfalls**: What common mistakes should we avoid?
        
        Provide a structured analysis plan that will guide our deep reasoning process.
        """
        
        analysis_plan = await self._generate_reasoning_plan(decomposition_prompt)
        
        # Step 2: Multi-strategy reasoning
        reasoning_results = await asyncio.gather(
            self._analytical_reasoning(problem, analysis_plan),
            self._creative_exploration(problem, analysis_plan),
            self._systematic_verification(problem, analysis_plan),
            self._ethical_evaluation(problem, analysis_plan)
        )
        
        # Step 3: Synthesis and validation
        synthesis_result = await self._synthesize_reasoning(
            problem, analysis_plan, reasoning_results
        )
        
        # Step 4: Self-critique and refinement
        final_result = await self._self_critique_and_refine(
            problem, synthesis_result
        )
        
        return {
            "problem": problem,
            "analysis_plan": analysis_plan,
            "reasoning_results": reasoning_results,
            "synthesis": synthesis_result,
            "final_analysis": final_result,
            "confidence_score": final_result.get("confidence", 0),
            "reasoning_trace": self._extract_reasoning_trace(reasoning_results)
        }
    
    async def _analytical_reasoning(self, problem: str, plan: Dict) -> Dict:
        """Systematic analytical reasoning with step-by-step logic"""
        
        analytical_prompt = f"""
        Using systematic analytical reasoning, let's solve this step-by-step:
        
        Problem: {problem}
        Analysis Plan: {plan['structured_approach']}
        
        **Analytical Framework:**
        
        Step 1: **Evidence Gathering**
        - What facts do we know for certain?
        - What assumptions are we making?
        - What data or information is missing?
        
        Step 2: **Logical Structure**
        - What are the cause-and-effect relationships?
        - How do different components interact?
        - What are the dependencies and constraints?
        
        Step 3: **Systematic Analysis**
        - Apply relevant frameworks or models
        - Consider multiple perspectives and stakeholders
        - Evaluate alternatives and trade-offs
        
        Step 4: **Logical Conclusion**
        - What conclusions can we draw with high confidence?
        - What uncertainties remain?
        - What recommendations or next steps follow logically?
        
        Please work through each step methodically, showing your reasoning at each stage.
        """
        
        return await self._execute_reasoning_strategy("analytical", analytical_prompt)
    
    async def _creative_exploration(self, problem: str, plan: Dict) -> Dict:
        """Tree-of-Thoughts creative exploration for innovative solutions"""
        
        creative_prompt = f"""
        Let's explore this problem creatively using Tree-of-Thoughts reasoning:
        
        Problem: {problem}
        
        **Creative Exploration Framework:**
        
        🌳 **Thought Tree Generation:**
        
        **Branch 1: Conventional Approaches**
        - Standard solution: [reasoning path 1]
        - Modified approach: [reasoning path 2]
        - Evaluation: pros/cons, feasibility
        
        **Branch 2: Innovative Perspectives**  
        - What if we approached this completely differently?
        - Analogies from other domains: [reasoning path 3]
        - Unconventional solutions: [reasoning path 4]
        
        **Branch 3: Future-Focused Thinking**
        - Long-term implications: [reasoning path 5]
        - Emerging trends impact: [reasoning path 6]
        - Scalability considerations: [reasoning path 7]
        
        **Branch Evaluation:**
        For each reasoning path, evaluate:
        - Creativity score (1-10)
        - Feasibility score (1-10)  
        - Potential impact (1-10)
        - Risk assessment (1-10)
        
        **Synthesis:**
        Combine the best elements from different branches to create an optimal solution.
        """
        
        return await self._execute_reasoning_strategy("creative", creative_prompt)

class AgenticWorkflowSystem:
    def __init__(self):
        self.agent_registry = {}
        self.workflow_engine = WorkflowEngine()
        self.coordination_system = AgentCoordination()
    
    async def create_multi_agent_solution(self, complex_task: str) -> Dict:
        """Design and execute multi-agent solution for complex tasks"""
        
        # Step 1: Task analysis and agent planning
        agent_plan = await self._design_agent_architecture(complex_task)
        
        # Step 2: Agent instantiation and specialization
        specialized_agents = await self._create_specialized_agents(agent_plan)
        
        # Step 3: Workflow orchestration
        workflow_result = await self._execute_coordinated_workflow(
            complex_task, specialized_agents, agent_plan
        )
        
        # Step 4: Result synthesis and validation
        final_result = await self._synthesize_agent_results(workflow_result)
        
        return {
            "task": complex_task,
            "agent_architecture": agent_plan,
            "workflow_execution": workflow_result,
            "final_solution": final_result,
            "performance_metrics": self._calculate_performance_metrics(workflow_result)
        }
    
    async def _design_agent_architecture(self, task: str) -> Dict:
        """Design optimal agent architecture for complex task"""
        
        architecture_prompt = f"""
        Design a multi-agent system to solve this complex task:
        
        Task: {task}
        
        **Agent Architecture Design:**
        
        1. **Task Decomposition:**
           - Break the task into logical subtasks
           - Identify dependencies between subtasks
           - Determine parallel vs sequential execution needs
        
        2. **Agent Specialization:**
           - What specialized agents do we need?
           - What unique capabilities should each agent have?
           - How should agents communicate and coordinate?
        
        3. **Workflow Design:**
           - What is the optimal sequence of agent interactions?
           - Where are the decision points and branching logic?
           - How do we handle failures and edge cases?
        
        4. **Quality Assurance:**
           - How will we validate intermediate results?
           - What quality gates should we implement?
           - How do we ensure consistency across agents?
        
        Provide a detailed agent architecture specification.
        """
        
        return await self._execute_architecture_design(architecture_prompt)

# Advanced Prompt Engineering Patterns
class PromptOptimizationFramework:
    def __init__(self):
        self.optimization_strategies = [
            "systematic_variation",
            "performance_testing", 
            "cross_model_validation",
            "user_feedback_integration"
        ]
    
    async def optimize_prompt_performance(self, 
                                        base_prompt: str,
                                        test_cases: List[Dict],
                                        success_criteria: Dict) -> Dict:
        """Systematically optimize prompt performance"""
        
        # Generate prompt variations using different techniques
        prompt_variations = await self._generate_prompt_variations(base_prompt)
        
        # Test each variation against test cases
        performance_results = await self._test_prompt_variations(
            prompt_variations, test_cases, success_criteria
        )
        
        # Analyze performance patterns
        optimization_insights = await self._analyze_performance_patterns(
            performance_results
        )
        
        # Generate optimized prompt based on insights
        optimized_prompt = await self._synthesize_optimized_prompt(
            base_prompt, optimization_insights
        )
        
        return {
            "original_prompt": base_prompt,
            "variations_tested": len(prompt_variations),
            "performance_results": performance_results,
            "optimization_insights": optimization_insights,
            "optimized_prompt": optimized_prompt,
            "improvement_metrics": self._calculate_improvement_metrics(
                performance_results
            )
        }
```

## Configuration Reference

**Config Location**: `C:\Users\luizg\temp-project-test\config\agents\ai-ml\prompt-engineer\config.yaml`

## Advanced Prompting Methodologies

### Reasoning Techniques
- **Chain-of-Thought (CoT)**: Step-by-step reasoning for complex problems
- **Tree-of-Thoughts (ToT)**: Branching exploration of multiple reasoning paths  
- **Self-Consistency**: Multiple reasoning attempts for improved reliability
- **Step-Back Prompting**: High-level reasoning before detailed analysis

### Action-Oriented Techniques
- **Reason-and-Act (ReAct)**: Combining reasoning with action execution
- **Tool Use Integration**: AI agents that effectively use external tools
- **Planning & Decomposition**: Breaking complex tasks into manageable steps
- **Workflow Orchestration**: Multi-step process management and coordination

### Meta-Techniques
- **Meta-Prompting**: Prompts that generate other optimized prompts
- **Role-Playing**: Specialized AI personas for different domains and tasks
- **Structured Outputs**: Consistent, parseable response formatting
- **Dynamic Adaptation**: Prompts that adapt based on context and performance

### Safety & Ethics
- **Bias Mitigation**: Systematic approaches to reduce AI bias
- **Adversarial Defense**: Protection against prompt injection attacks
- **Ethical Frameworks**: Comprehensive ethical AI guidelines and implementation
- **Harm Prevention**: Systems to prevent harmful or inappropriate AI outputs

The Prompt Engineer Agent is your master-level partner for creating sophisticated AI systems that push the boundaries of what's possible with language models while maintaining the highest standards for safety, ethics, and reliability.