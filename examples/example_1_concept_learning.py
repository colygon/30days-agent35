"""
Example 1: Learning Streamlit Concepts with AI Agents

This example demonstrates how to use the CrewAI-powered learning agents
to understand Streamlit concepts interactively.
"""

import streamlit as st
import os
import sys

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crewai_integration.crew import StreamlitLearningCrew

# Page configuration
st.set_page_config(
    page_title="Streamlit Concept Learning Assistant",
    page_icon="🎓",
    layout="wide"
)

st.title("🎓 Streamlit Concept Learning Assistant")
st.markdown("""
Learn Streamlit concepts with the help of an AI-powered tutorial guide!
Select a concept and your skill level to get a personalized explanation.
""")

# Sidebar for configuration
with st.sidebar:
    st.header("Configuration")
    api_key = st.text_input("OpenAI API Key", type="password", help="Required for AI agents")

    if api_key:
        os.environ["OPENAI_API_KEY"] = api_key
        st.success("API Key configured!")
    else:
        st.warning("Please enter your OpenAI API Key to use the learning assistant")

# Main interface
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("What would you like to learn?")

    # Predefined concepts
    common_concepts = [
        "st.write",
        "st.dataframe",
        "st.columns",
        "Session State",
        "st.cache_data",
        "st.form",
        "st.selectbox",
        "Custom Components",
        "File Upload",
        "Deployment"
    ]

    concept_type = st.radio(
        "Choose input method:",
        ["Select from common topics", "Enter custom topic"]
    )

    if concept_type == "Select from common topics":
        concept = st.selectbox("Select a concept:", common_concepts)
    else:
        concept = st.text_input("Enter a Streamlit concept or feature:")

with col2:
    st.subheader("Your Level")
    user_level = st.select_slider(
        "Skill Level",
        options=["beginner", "intermediate", "advanced"],
        value="beginner"
    )

# Learning section
if concept and api_key:
    if st.button("Learn This Concept", type="primary"):
        with st.spinner(f"Your AI tutor is preparing an explanation of '{concept}'..."):
            try:
                # Initialize the learning crew
                crew = StreamlitLearningCrew()

                # Get explanation
                result = crew.learn_concept(concept=concept, user_level=user_level)

                # Display result
                st.success("Here's your personalized learning content!")
                st.markdown("---")
                st.markdown(result)

            except Exception as e:
                st.error(f"An error occurred: {str(e)}")
                st.info("Make sure you have set up your OpenAI API key correctly.")

elif concept and not api_key:
    st.warning("Please enter your OpenAI API Key in the sidebar to start learning!")

# Information section
with st.expander("ℹ️ About This Learning Assistant"):
    st.markdown("""
    This interactive learning assistant uses CrewAI agents to provide personalized
    Streamlit tutorials and explanations.

    **The Tutorial Guide Agent** specializes in:
    - Breaking down complex concepts into simple terms
    - Providing practical code examples
    - Offering best practices and tips
    - Adapting explanations to your skill level

    **How to use:**
    1. Enter your OpenAI API key in the sidebar
    2. Choose a concept you want to learn
    3. Select your skill level
    4. Click "Learn This Concept" to get a personalized explanation

    **Tips:**
    - Start with beginner topics if you're new to Streamlit
    - Try custom topics for specific questions
    - The explanations include code examples you can try immediately
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p>Powered by CrewAI | Part of 30 Days of Streamlit</p>
</div>
""", unsafe_allow_html=True)
