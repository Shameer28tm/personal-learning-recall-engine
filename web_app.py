import streamlit as st
from ui.layout import render_layout
from ui.pages.add_learning import render_add
from ui.pages.recall import render_recall
from ui.pages.timeline import render_timeline
from ui.pages.summary import render_summary
from ui.pages.settings import render_settings

render_layout()

st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Go to",
    [
        "➕ Add Learning",
        "🔍 Recall",
        "🕒 Timeline",
        "📊 Weekly Summary",
        "⚙ Settings"
    ]
)

if page == "➕ Add Learning":
    render_add()
elif page == "🔍 Recall":
    render_recall()
elif page == "🕒 Timeline":
    render_timeline()
elif page == "📊 Weekly Summary":
    render_summary()
elif page == "⚙ Settings":
    render_settings()