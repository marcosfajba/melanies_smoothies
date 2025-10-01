import streamlit as st
import pandas as pd
import numpy as np

# Title and description
st.title("🌟 My First Streamlit App")
st.write("This is a simple interactive Streamlit demo.")

# Input widgets
name = st.text_input("What's your name?")
number = st.slider("Pick a number", 1, 100, 25)

# Output based on input
if name:
    st.write(f"Hello, **{name}**! 👋 You picked the number **{number}**.")

# Create some random data
data = pd.DataFrame(
    np.random.randn(20, 3),
    columns=['A', 'B', 'C']
)

# Show dataframe
st.subheader("Random Data")
st.write(data)

# Plot chart
st.subheader("Line Chart")
st.line_chart(data)
