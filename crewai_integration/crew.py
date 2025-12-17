"""
Streamlit Learning Crew
Orchestrates multiple agents working together to help users learn Streamlit.
"""

from crewai import Crew, Process
from .agents import StreamlitLearningAgents
from .tasks import StreamlitLearningTasks


class StreamlitLearningCrew:
    """Main crew for Streamlit learning assistance."""

    def __init__(self, llm=None):
        """Initialize the learning crew.

        Args:
            llm: Optional language model to use for all agents
        """
        self.agents_factory = StreamlitLearningAgents(llm=llm)
        self.tasks_factory = StreamlitLearningTasks()

        # Initialize agents
        self.tutorial_guide = self.agents_factory.tutorial_guide_agent()
        self.code_reviewer = self.agents_factory.code_reviewer_agent()
        self.project_mentor = self.agents_factory.project_mentor_agent()

    def learn_concept(self, concept, user_level="beginner"):
        """Help user learn a specific Streamlit concept.

        Args:
            concept: The concept to learn
            user_level: User's skill level

        Returns:
            The crew execution result
        """
        task = self.tasks_factory.explain_concept_task(
            agent=self.tutorial_guide,
            concept=concept,
            user_level=user_level
        )

        crew = Crew(
            agents=[self.tutorial_guide],
            tasks=[task],
            process=Process.sequential,
            verbose=True
        )

        return crew.kickoff()

    def review_code(self, code_snippet, focus_areas=None):
        """Get code review feedback.

        Args:
            code_snippet: The code to review
            focus_areas: Optional specific areas to focus on

        Returns:
            The crew execution result
        """
        task = self.tasks_factory.review_code_task(
            agent=self.code_reviewer,
            code_snippet=code_snippet,
            focus_areas=focus_areas
        )

        crew = Crew(
            agents=[self.code_reviewer],
            tasks=[task],
            process=Process.sequential,
            verbose=True
        )

        return crew.kickoff()

    def plan_project(self, project_description, requirements=None):
        """Get help planning a Streamlit project.

        Args:
            project_description: Description of the project
            requirements: Optional specific requirements

        Returns:
            The crew execution result
        """
        task = self.tasks_factory.project_planning_task(
            agent=self.project_mentor,
            project_description=project_description,
            requirements=requirements
        )

        crew = Crew(
            agents=[self.project_mentor],
            tasks=[task],
            process=Process.sequential,
            verbose=True
        )

        return crew.kickoff()

    def debug_issue(self, error_description, code_context=None):
        """Get help debugging an issue.

        Args:
            error_description: Description of the error
            code_context: Optional code context

        Returns:
            The crew execution result
        """
        task = self.tasks_factory.debug_assistance_task(
            agent=self.code_reviewer,
            error_description=error_description,
            code_context=code_context
        )

        crew = Crew(
            agents=[self.code_reviewer],
            tasks=[task],
            process=Process.sequential,
            verbose=True
        )

        return crew.kickoff()

    def create_tutorial(self, topic, duration_minutes=30):
        """Generate a custom tutorial.

        Args:
            topic: The tutorial topic
            duration_minutes: Expected completion time

        Returns:
            The crew execution result
        """
        task = self.tasks_factory.tutorial_creation_task(
            agent=self.tutorial_guide,
            topic=topic,
            duration_minutes=duration_minutes
        )

        crew = Crew(
            agents=[self.tutorial_guide],
            tasks=[task],
            process=Process.sequential,
            verbose=True
        )

        return crew.kickoff()

    def comprehensive_learning_session(self, project_idea):
        """Run a comprehensive learning session with multiple agents.

        This method demonstrates agent collaboration by having the project mentor
        plan the project, the tutorial guide create learning materials, and the
        code reviewer provide best practices.

        Args:
            project_idea: The project idea to work on

        Returns:
            The crew execution result
        """
        # Task 1: Project mentor plans the project
        planning_task = self.tasks_factory.project_planning_task(
            agent=self.project_mentor,
            project_description=project_idea
        )

        # Task 2: Tutorial guide creates a learning path
        tutorial_task = Task(
            description=f"""Based on the project plan, create a learning path to help
            the user build: {project_idea}

            Include:
            1. Key concepts they need to learn
            2. Recommended order of learning
            3. Practical exercises for each concept
            4. Resources for each learning step""",
            agent=self.tutorial_guide,
            expected_output="A structured learning path with exercises and resources"
        )

        # Task 3: Code reviewer provides best practices
        best_practices_task = Task(
            description=f"""Provide a best practices guide for building: {project_idea}

            Cover:
            1. Code organization patterns
            2. Performance optimization tips
            3. Common pitfalls to avoid
            4. Security considerations
            5. Testing strategies
            6. Deployment best practices""",
            agent=self.code_reviewer,
            expected_output="A comprehensive best practices guide"
        )

        crew = Crew(
            agents=[self.project_mentor, self.tutorial_guide, self.code_reviewer],
            tasks=[planning_task, tutorial_task, best_practices_task],
            process=Process.sequential,
            verbose=True
        )

        return crew.kickoff()
