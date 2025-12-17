"""
Example 2: AI-Powered Code Review Assistant

This example demonstrates how to get detailed code reviews and feedback
from an experienced Streamlit code reviewer agent.
"""

import streamlit as st
import os
import sys

# Add parent directory to path for imports
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from crewai_integration.crew import StreamlitLearningCrew

# Page configuration
st.set_page_config(
    page_title="Streamlit Code Review Assistant",
    page_icon="🔍",
    layout="wide"
)

st.title("🔍 Streamlit Code Review Assistant")
st.markdown("""
Get expert feedback on your Streamlit code from an AI-powered code reviewer.
Paste your code below and receive detailed, constructive feedback.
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

    st.header("Review Focus Areas")
    st.markdown("Select specific areas to focus on (optional):")

    focus_performance = st.checkbox("Performance optimization")
    focus_ux = st.checkbox("User experience")
    focus_best_practices = st.checkbox("Best practices")
    focus_security = st.checkbox("Security")
    focus_structure = st.checkbox("Code structure")

    focus_areas = []
    if focus_performance:
        focus_areas.append("performance optimization")
    if focus_ux:
        focus_areas.append("user experience")
    if focus_best_practices:
        focus_areas.append("best practices")
    if focus_security:
        focus_areas.append("security")
    if focus_structure:
        focus_areas.append("code structure")

# Main interface
st.subheader("Your Streamlit Code")

# Example code snippets
example_snippets = {
    "None": "",
    "Simple Data Display": """import streamlit as st
import pandas as pd

# Load data
data = pd.read_csv('data.csv')

# Display data
st.write(data)

# Filter data
selected_column = st.selectbox('Select column', data.columns)
st.write(data[selected_column])""",
    "Form with State": """import streamlit as st

# Form without proper state management
with st.form("my_form"):
    name = st.text_input("Name")
    age = st.number_input("Age")
    submit = st.form_submit_button("Submit")

if submit:
    st.write(f"Hello {name}, you are {age} years old")
    # Process data
    result = name.upper()
    st.write(result)""",
    "Data Caching": """import streamlit as st
import pandas as pd
import time

def load_data():
    time.sleep(3)
    df = pd.read_csv('large_file.csv')
    return df

# Load data without caching
data = load_data()
st.dataframe(data)

# Filter data
category = st.selectbox('Category', data['category'].unique())
filtered = data[data['category'] == category]
st.dataframe(filtered)"""
}

example_choice = st.selectbox(
    "Load an example (or write your own below):",
    list(example_snippets.keys())
)

code_input = st.text_area(
    "Paste your Streamlit code here:",
    value=example_snippets[example_choice],
    height=300,
    help="Enter the Streamlit code you'd like reviewed"
)

# Review section
col1, col2, col3 = st.columns([1, 1, 2])

with col1:
    review_button = st.button("Get Code Review", type="primary")

with col2:
    if st.button("Clear"):
        st.rerun()

if code_input and api_key and review_button:
    with st.spinner("Your AI code reviewer is analyzing your code..."):
        try:
            # Initialize the learning crew
            crew = StreamlitLearningCrew()

            # Get code review
            result = crew.review_code(
                code_snippet=code_input,
                focus_areas=focus_areas if focus_areas else None
            )

            # Display result
            st.success("Code Review Complete!")
            st.markdown("---")

            # Create tabs for different aspects
            tab1, tab2 = st.tabs(["📋 Full Review", "💡 Quick Summary"])

            with tab1:
                st.markdown(result)

            with tab2:
                st.info("""
                The full review includes:
                - Code correctness and functionality analysis
                - Streamlit best practices recommendations
                - Performance optimization suggestions
                - User experience improvements
                - Security considerations
                - Enhancement opportunities
                """)

        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
            st.info("Make sure you have set up your OpenAI API key correctly.")

elif code_input and not api_key:
    st.warning("Please enter your OpenAI API Key in the sidebar to get a code review!")

elif not code_input and review_button:
    st.warning("Please enter some code to review!")

# Information section
with st.expander("ℹ️ About This Code Review Assistant"):
    st.markdown("""
    This AI-powered code reviewer helps you improve your Streamlit applications by
    providing detailed, constructive feedback.

    **The Code Reviewer Agent** specializes in:
    - Identifying potential bugs and issues
    - Suggesting performance optimizations
    - Teaching Streamlit best practices
    - Improving code structure and readability
    - Enhancing user experience
    - Addressing security concerns

    **How to use:**
    1. Enter your OpenAI API key in the sidebar
    2. Paste your Streamlit code or select an example
    3. Optionally select specific focus areas
    4. Click "Get Code Review"

    **Tips:**
    - Include context in your code comments for better reviews
    - Use focus areas to get targeted feedback
    - Try the example snippets to see what kind of feedback you'll get
    - Apply the suggestions iteratively and re-submit for follow-up reviews
    """)

# Footer
st.markdown("---")
st.markdown("""
<div style='text-align: center'>
    <p>Powered by CrewAI | Part of 30 Days of Streamlit</p>
</div>
""", unsafe_allow_html=True)
