import streamlit as st

st.title("Data Sources")

st.write("This module will show active and future data sources.")

st.table(
    {
        "Source": ["Stack Overflow", "GitHub", "PyPI", "npm", "Job Market"],
        "Status": ["Active base source", "Future", "Future", "Future", "Future"]
    }
)
