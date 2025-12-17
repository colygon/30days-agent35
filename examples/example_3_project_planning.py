"""
Example 3: AI-Powered Project Planning Assistant

This example demonstrates how to use AI agents to plan and architect
complete Streamlit applications from concept to deployment.
"""

import streamlit as st
import os
import sys

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crewai_integration.crew import StreamlitLearningCrew

# Page configuration
st.set_page_config(
    page_title="Streamlit Project Planning Assistant",
    page_icon="🚀",
    layout="wide"
)

st.title("🚀 Streamlit Project Planning Assistant")
st.markdown("""
Transform your app idea into a detailed project plan with the help of an AI project mentor.
Get guidance on architecture, features, implementation steps, and deployment strategy.
""")

# Sidebar for configuration
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("OpenAI API Key", type="password", help="Required for AI agents")

    if api_key:
        os.environ["OPENAI_API_KEY"] = api_key
        st.success("API Key configured!")
    else:
        st.warning("Please enter your OpenAI API Key")

    st.markdown("---")

    st.header("Planning Mode")
    planning_mode = st.radio(
        "Choose planning depth:",
        ["Quick Plan", "Detailed Plan", "Comprehensive Learning Session"]
    )

    st.markdown("---")

    st.header("Project Type")
    project_types = st.multiselect(
        "Select relevant categories:",
        ["Data Visualization", "Dashboard", "Data Analysis", "Machine Learning",
         "NLP", "Computer Vision", "Database App", "API Integration",
         "File Processing", "Real-time Data", "Multi-page App"]
    )

# Main interface
st.subheader("Describe Your Project Idea")

# Project idea input
col1, col2 = st.columns([3, 1])

with col1:
    # Example project ideas
    example_projects = {
        "Custom Idea": "",
        "Sales Dashboard": "A sales analytics dashboard that displays real-time sales data, trends, and KPIs with interactive filters",
        "ML Model Deployment": "An app to deploy and test a trained machine learning model with user inputs and predictions",
        "Document Analyzer": "A tool to upload and analyze text documents using NLP for sentiment analysis and key phrase extraction",
        "Data Cleaning Tool": "An interactive data cleaning and preprocessing application with visualization of data quality issues",
        "Portfolio Tracker": "A personal finance app to track investment portfolio performance with charts and alerts"
    }

    example_choice = st.selectbox(
        "Load an example or describe your own:",
        list(example_projects.keys())
    )

    project_description = st.text_area(
        "Project Description:",
        value=example_projects[example_choice],
        height=150,
        help="Describe what you want to build"
    )

with col2:
    st.metric("Est. Complexity", "Medium" if len(project_description) > 50 else "Simple")
    if project_types:
        st.write("**Categories:**")
        for ptype in project_types:
            st.markdown(f"- {ptype}")

# Additional requirements
with st.expander("➕ Add Specific Requirements (Optional)"):
    st.markdown("Add any specific requirements or constraints:")

    col_a, col_b = st.columns(2)

    with col_a:
        req_users = st.text_input("Expected users/scale")
        req_data = st.text_input("Data sources")
        req_features = st.text_area("Must-have features", height=100)

    with col_b:
        req_tech = st.text_input("Required technologies")
        req_timeline = st.text_input("Timeline/deadline")
        req_constraints = st.text_area("Constraints/limitations", height=100)

    # Compile requirements
    requirements_list = []
    if req_users:
        requirements_list.append(f"Expected users/scale: {req_users}")
    if req_data:
        requirements_list.append(f"Data sources: {req_data}")
    if req_features:
        requirements_list.append(f"Must-have features: {req_features}")
    if req_tech:
        requirements_list.append(f"Required technologies: {req_tech}")
    if req_timeline:
        requirements_list.append(f"Timeline: {req_timeline}")
    if req_constraints:
        requirements_list.append(f"Constraints: {req_constraints}")
    if project_types:
        requirements_list.append(f"Project categories: {', '.join(project_types)}")

    requirements = "\n".join(requirements_list) if requirements_list else None

# Action buttons
col1, col2, col3 = st.columns([1, 1, 2])

with col1:
    plan_button = st.button("Create Project Plan", type="primary")

with col2:
    if st.button("Clear"):
        st.rerun()

# Planning section
if project_description and api_key and plan_button:
    with st.spinner("Your AI project mentor is creating a detailed plan..."):
        try:
            # Initialize the learning crew
            crew = StreamlitLearningCrew()

            # Get project plan based on mode
            if planning_mode == "Comprehensive Learning Session":
                st.info("Running a comprehensive session with multiple AI agents collaborating...")
                result = crew.comprehensive_learning_session(project_description)
            else:
                result = crew.plan_project(
                    project_description=project_description,
                    requirements=requirements
                )

            # Display result
            st.success("Project Plan Complete!")
            st.markdown("---")

            # Create tabs for organized display
            if planning_mode == "Comprehensive Learning Session":
                tab1, tab2, tab3, tab4 = st.tabs([
                    "📋 Project Plan",
                    "🎓 Learning Path",
                    "✅ Best Practices",
                    "📊 Summary"
                ])

                with tab1:
                    st.markdown("## Project Plan")
                    st.markdown(result)

                with tab2:
                    st.markdown("## Learning Path")
                    st.info("This section includes the learning path created by the Tutorial Guide agent")

                with tab3:
                    st.markdown("## Best Practices")
                    st.info("This section includes best practices from the Code Reviewer agent")

                with tab4:
                    st.markdown("## Summary")
                    st.write("**Key Takeaways:**")
                    st.markdown("""
                    - Review the project plan for architecture and structure
                    - Follow the learning path to build your skills
                    - Apply best practices throughout development
                    - Iterate and refine based on feedback
                    """)

            else:
                tab1, tab2 = st.tabs(["📋 Full Plan", "🎯 Next Steps"])

                with tab1:
                    st.markdown(result)

                with tab2:
                    st.markdown("""
                    ### Recommended Next Steps:

                    1. **Review the plan** - Make sure it aligns with your vision
                    2. **Set up your environment** - Install required dependencies
                    3. **Start with MVP** - Build the minimum viable product first
                    4. **Iterate** - Add features incrementally
                    5. **Test frequently** - Test each feature as you build
                    6. **Get feedback** - Use the Code Review assistant for feedback
                    7. **Deploy** - Follow the deployment guidelines in the plan

                    **Pro Tip:** Use the Code Review assistant (Example 2) as you build each component!
                    """)

        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
            st.info("Make sure you have set up your OpenAI API key correctly.")

elif project_description and not api_key:
    st.warning("Please enter your OpenAI API Key in the sidebar!")

elif not project_description and plan_button:
    st.warning("Please describe your project idea first!")

# Information section
with st.expander("ℹ️ About This Project Planning Assistant"):
    st.markdown("""
    This AI-powered project mentor helps you transform ideas into actionable project plans.

    **The Project Mentor Agent** specializes in:
    - Breaking down complex projects into manageable steps
    - Recommending appropriate Streamlit components and architecture
    - Providing guidance on data flow and state management
    - Suggesting best practices for scalability and performance
    - Planning deployment strategies
    - Creating development milestones

    **Planning Modes:**

    - **Quick Plan**: Fast overview of your project structure and key components
    - **Detailed Plan**: Comprehensive planning with all architectural details
    - **Comprehensive Learning Session**: Multiple AI agents collaborate to create a complete
      learning path including project plan, tutorials, and best practices

    **How to use:**
    1. Enter your OpenAI API key in the sidebar
    2. Describe your project idea or select an example
    3. Optionally add specific requirements
    4. Choose a planning mode
    5. Click "Create Project Plan"

    **Tips:**
    - Be specific about what you want to build
    - Include any constraints or requirements upfront
    - Try the Comprehensive Learning Session for complex projects
    - Use the generated plan as a roadmap for development
    - Come back to refine the plan as your project evolves
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p>Powered by CrewAI | Part of 30 Days of Streamlit</p>
</div>
""", unsafe_allow_html=True)
