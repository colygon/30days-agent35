# CrewAI Integration Examples

This directory contains example applications demonstrating how to use CrewAI agents to enhance the learning experience in the 30 Days of Streamlit challenge.

## Overview

The CrewAI integration adds AI-powered learning assistants that help users:
- Learn Streamlit concepts interactively
- Get code reviews and feedback
- Plan and architect complete applications
- Debug issues and solve problems

## Examples

### Example 1: Concept Learning Assistant (`example_1_concept_learning.py`)

An interactive learning assistant powered by the Tutorial Guide agent.

**Features:**
- Select from common Streamlit concepts or enter custom topics
- Adjust explanations based on skill level (beginner/intermediate/advanced)
- Get detailed explanations with code examples
- Learn best practices and common pitfalls

**How to run:**
```bash
streamlit run examples/example_1_concept_learning.py
```

### Example 2: Code Review Assistant (`example_2_code_review.py`)

Get expert feedback on your Streamlit code from an AI code reviewer.

**Features:**
- Paste your code for detailed review
- Focus on specific areas (performance, UX, security, etc.)
- Get constructive, educational feedback
- Learn best practices through examples
- Pre-loaded example code snippets

**How to run:**
```bash
streamlit run examples/example_2_code_review.py
```

### Example 3: Project Planning Assistant (`example_3_project_planning.py`)

Transform your app idea into a detailed project plan with AI guidance.

**Features:**
- Describe your project idea
- Add specific requirements and constraints
- Choose planning depth (Quick/Detailed/Comprehensive)
- Get architecture recommendations
- Receive development milestones and deployment strategy
- Comprehensive mode: Multiple agents collaborate for complete learning path

**How to run:**
```bash
streamlit run examples/example_3_project_planning.py
```

## Setup

### Prerequisites

1. Python 3.9 or higher
2. OpenAI API key

### Installation

1. Install dependencies:
```bash
pip install -r ../requirements.txt
```

2. Set your OpenAI API key (or enter it in the app sidebar):
```bash
export OPENAI_API_KEY='your-api-key-here'
```

## The Three Learning Agents

### 1. Tutorial Guide Agent
**Role:** Streamlit Tutorial Guide
**Specialization:** Explaining concepts and providing step-by-step guidance

This agent excels at:
- Breaking down complex concepts into simple terms
- Providing practical code examples
- Adapting explanations to different skill levels
- Offering encouragement and support to learners

### 2. Code Reviewer Agent
**Role:** Streamlit Code Reviewer
**Specialization:** Reviewing code and teaching best practices

This agent excels at:
- Identifying bugs and potential issues
- Suggesting performance optimizations
- Teaching Streamlit best practices
- Providing constructive, educational feedback
- Security and code quality analysis

### 3. Project Mentor Agent
**Role:** Streamlit Project Mentor
**Specialization:** Planning and architecting complete applications

This agent excels at:
- Breaking down projects into manageable steps
- Recommending appropriate architecture
- Planning data flow and state management
- Creating development roadmaps
- Deployment strategy guidance
- Can delegate to other agents for specialized help

## Agent Collaboration

In the Comprehensive Learning Session mode (Example 3), all three agents work together:

1. **Project Mentor** creates the overall project plan and architecture
2. **Tutorial Guide** develops a learning path with exercises
3. **Code Reviewer** provides best practices and quality guidelines

This collaborative approach gives you a complete learning experience for building your application.

## Customization

You can customize the agents by modifying:
- `crewai_integration/agents.py` - Agent definitions and behaviors
- `crewai_integration/tasks.py` - Task templates and structures
- `crewai_integration/crew.py` - Crew orchestration and workflows

## Tips for Best Results

1. **Be specific** - The more details you provide, the better the guidance
2. **Iterate** - Use the assistants multiple times as you develop
3. **Combine tools** - Use the concept learner, then code reviewer as you build
4. **Experiment** - Try different skill levels and focus areas
5. **Learn actively** - Apply the suggestions and see what happens

## Troubleshooting

**Issue:** "API key not configured"
- **Solution:** Enter your OpenAI API key in the sidebar

**Issue:** "Module not found: crewai"
- **Solution:** Run `pip install -r ../requirements.txt`

**Issue:** Slow responses
- **Solution:** This is normal - AI agents take time to think and generate quality responses

**Issue:** Error messages about rate limits
- **Solution:** You may have hit OpenAI API rate limits. Wait a moment and try again.

## Learn More

- [CrewAI Documentation](https://docs.crewai.com/)
- [Streamlit Documentation](https://docs.streamlit.io/)
- [LangChain Documentation](https://python.langchain.com/)

## Contributing

Found a way to improve these examples? Suggestions for new agents or tasks? Contributions are welcome!
