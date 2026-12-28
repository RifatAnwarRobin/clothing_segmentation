import streamlit as st

st.set_page_config(page_title="My Streamlit App", layout="wide")
pages={
    "General":[
        st.Page("views/home.py", title="Home", icon=":material/home:", default=True),
        st.Page("views/analytics.py", title="Analytics", icon=":material/bar_chart:"),
    ],
    "Admin": [
        st.Page("views/settings.py", title="Settings", icon=":material/settings:"),
    ],
}

pg = st.navigation(pages, position="sidebar")  # or "top"
pg.run()