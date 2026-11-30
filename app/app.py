"""Student Stress Check: entry point. Sets up the look, the sidebar and the page navigation.

Run from the project root:  streamlit run app/app.py
"""
import sys

from pathlib import Path

import streamlit as st

HERE = Path(__file__).resolve().parent
sys.path.append(str(HERE.parent))  # project root, for `src`
sys.path.append(str(HERE))         # app folder, for `ui`

st.set_page_config(page_title="Student Stress Check", page_icon="🌿", layout="wide")

from ui import inject_css, sidebar_note  # noqa: E402
from src.scoring import load_reference  # noqa: E402

inject_css()
st.logo(str(HERE / "assets" / "logo.svg"), size="large")

navigation = st.navigation(
    [
        st.Page("views/self_check.py", title="Self-Check", icon=":material/checklist:", default=True),
        st.Page("views/insights.py", title="Campus Insights", icon=":material/bar_chart:"),
        st.Page("views/about.py", title="About", icon=":material/info:"),
    ]
)

try:
    n_students = load_reference()["n_respondents"]
except FileNotFoundError:
    n_students = 610
with st.sidebar:
    sidebar_note(n_students)

navigation.run()