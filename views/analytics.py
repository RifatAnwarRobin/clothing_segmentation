# views/analytics.py
import streamlit as st

st.title("Analytics")
st.line_chart({"x": [1, 2, 3], "y": [10, 25, 18]})