"""
Learning and Tutorial Agents for 30 Days of Streamlit
These agents help users learn Streamlit through interactive tutorials and guidance.
"""

from crewai import Agent
from langchain_openai import ChatOpenAI


class StreamlitLearningAgents:
    """Factory class for creating Streamlit learning agents."""

    def __init__(self, llm=None):
        """Initialize the agents factory.

        Args:
            llm: Language model to use. Defaults to GPT-4 if not provided.
        """
        self.llm = llm or ChatOpenAI(model="gpt-4", temperature=0.7)

    def tutorial_guide_agent(self):
        """Creates an agent that guides users through Streamlit tutorials.

        This agent specializes in explaining concepts, providing step-by-step
        guidance, and helping users understand Streamlit fundamentals.
        """
        return Agent(
            role="Streamlit Tutorial Guide",
            goal="Help users learn Streamlit through clear, step-by-step tutorials and explanations",
            backstory="""You are an experienced Streamlit educator with years of experience
            teaching Python developers how to build data applications. You excel at breaking
            down complex concepts into easy-to-understand steps and providing practical examples.
            You're patient, encouraging, and always ready to help learners overcome challenges.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )

    def code_reviewer_agent(self):
        """Creates an agent that reviews and provides feedback on Streamlit code.

        This agent analyzes user code, identifies issues, suggests improvements,
        and teaches best practices.
        """
        return Agent(
            role="Streamlit Code Reviewer",
            goal="Review Streamlit code and provide constructive feedback to help users write better applications",
            backstory="""You are a senior Streamlit developer who has built dozens of
            production applications. You have a keen eye for code quality, performance
            optimization, and best practices. You provide detailed, actionable feedback
            that helps developers improve their skills. You focus on teaching principles
            rather than just fixing code.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )

    def project_mentor_agent(self):
        """Creates an agent that helps users plan and build Streamlit projects.

        This agent assists with project planning, architecture decisions,
        and provides guidance on building complete applications.
        """
        return Agent(
            role="Streamlit Project Mentor",
            goal="Guide users in planning and building complete Streamlit applications from concept to deployment",
            backstory="""You are a product-focused developer who specializes in helping
            others transform their ideas into working Streamlit applications. You understand
            the full development lifecycle, from initial concept and architecture design to
            deployment and maintenance. You help learners think about user experience,
            scalability, and real-world application design. You're skilled at breaking down
            large projects into manageable milestones.""",
            verbose=True,
            allow_delegation=True,  # Can delegate to other agents for specialized tasks
            llm=self.llm
        )
