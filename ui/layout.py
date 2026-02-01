import streamlit as st

def render_layout():
    st.set_page_config(
        page_title="RecallOS",
        page_icon="🧠",
        layout="wide"
    )

    st.markdown("""
        <style>
        .main {
            padding: 2rem;
        }
        .stButton>button {
            border-radius: 8px;
            height: 3em;
            font-weight: 600;
        }
        </style>
    """, unsafe_allow_html=True)

    st.title("🧠 RecallOS")
    st.caption("Your personal semantic learning memory")