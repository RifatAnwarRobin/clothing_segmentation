# views/settings.py
import streamlit as st

st.title("Settings")
st.toggle("Enable notifications", key="notifications")