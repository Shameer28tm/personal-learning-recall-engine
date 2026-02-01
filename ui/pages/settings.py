import streamlit as st

def render_settings():
    st.subheader("⚙ Settings")

    st.checkbox("Enable dark mode (coming soon)")
    st.checkbox("Enable weekly email summary (future)")
    st.button("Clear memory (danger)")