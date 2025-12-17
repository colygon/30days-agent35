"""
Tasks for Streamlit Learning Crew
Defines the tasks that agents can perform to help users learn Streamlit.
"""

from crewai import Task


class StreamlitLearningTasks:
    """Factory class for creating learning tasks."""

    @staticmethod
    def explain_concept_task(agent, concept, user_level="beginner"):
        """Create a task for explaining a Streamlit concept.

        Args:
            agent: The agent to assign this task to
            concept: The Streamlit concept to explain
            user_level: User's skill level (beginner, intermediate, advanced)

        Returns:
            Task: A CrewAI task for concept explanation
        """
        return Task(
            description=f"""Explain the Streamlit concept: {concept}

            User Level: {user_level}

            Provide:
            1. A clear definition
            2. When and why to use it
            3. A simple code example
            4. Common pitfalls to avoid
            5. Links to relevant documentation

            Tailor the explanation to a {user_level} user.""",
            agent=agent,
            expected_output=f"A comprehensive explanation of {concept} appropriate for a {user_level} user with code examples and best practices"
        )

    @staticmethod
    def review_code_task(agent, code_snippet, focus_areas=None):
        """Create a task for reviewing Streamlit code.

        Args:
            agent: The agent to assign this task to
            code_snippet: The code to review
            focus_areas: Optional list of specific areas to focus on

        Returns:
            Task: A CrewAI task for code review
        """
        focus = f"Focus particularly on: {', '.join(focus_areas)}" if focus_areas else ""

        return Task(
            description=f"""Review the following Streamlit code:

            ```python
            {code_snippet}
            ```

            {focus}

            Provide feedback on:
            1. Code correctness and functionality
            2. Streamlit best practices
            3. Performance considerations
            4. User experience improvements
            5. Security concerns (if any)
            6. Suggestions for enhancement

            Be constructive and educational in your feedback.""",
            agent=agent,
            expected_output="A detailed code review with specific suggestions for improvement and explanations of best practices"
        )

    @staticmethod
    def project_planning_task(agent, project_description, requirements=None):
        """Create a task for planning a Streamlit project.

        Args:
            agent: The agent to assign this task to
            project_description: Description of the project to build
            requirements: Optional specific requirements

        Returns:
            Task: A CrewAI task for project planning
        """
        req_text = f"\n\nSpecific Requirements:\n{requirements}" if requirements else ""

        return Task(
            description=f"""Help plan a Streamlit project:

            Project: {project_description}{req_text}

            Create a comprehensive project plan including:
            1. Project overview and objectives
            2. Key features breakdown
            3. Recommended app structure and file organization
            4. Required Streamlit components and widgets
            5. Data flow and state management approach
            6. External dependencies needed
            7. Development milestones
            8. Deployment considerations

            Provide actionable guidance for building this application.""",
            agent=agent,
            expected_output="A detailed project plan with architecture recommendations, implementation steps, and deployment strategy"
        )

    @staticmethod
    def debug_assistance_task(agent, error_description, code_context=None):
        """Create a task for debugging assistance.

        Args:
            agent: The agent to assign this task to
            error_description: Description of the error or issue
            code_context: Optional code context where the error occurs

        Returns:
            Task: A CrewAI task for debugging assistance
        """
        context = f"\n\nCode Context:\n```python\n{code_context}\n```" if code_context else ""

        return Task(
            description=f"""Help debug a Streamlit issue:

            Error/Issue: {error_description}{context}

            Provide:
            1. Analysis of what's causing the issue
            2. Step-by-step debugging approach
            3. Solution with corrected code
            4. Explanation of why the error occurred
            5. How to prevent similar issues in the future
            6. Testing recommendations

            Be thorough and educational in your response.""",
            agent=agent,
            expected_output="A complete debugging analysis with solution, explanation, and prevention strategies"
        )

    @staticmethod
    def tutorial_creation_task(agent, topic, duration_minutes=30):
        """Create a task for generating a custom tutorial.

        Args:
            agent: The agent to assign this task to
            topic: The tutorial topic
            duration_minutes: Expected time to complete the tutorial

        Returns:
            Task: A CrewAI task for tutorial creation
        """
        return Task(
            description=f"""Create a hands-on tutorial for: {topic}

            Target Duration: {duration_minutes} minutes

            The tutorial should include:
            1. Learning objectives
            2. Prerequisites
            3. Step-by-step instructions
            4. Complete code examples at each step
            5. Explanations of key concepts
            6. Exercises or challenges for practice
            7. Expected outputs/screenshots descriptions
            8. Next steps for further learning

            Make it engaging, practical, and easy to follow.""",
            agent=agent,
            expected_output=f"A complete {duration_minutes}-minute tutorial on {topic} with code examples and exercises"
        )
