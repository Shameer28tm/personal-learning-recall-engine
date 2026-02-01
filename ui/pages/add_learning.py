import streamlit as st
from memory import add_learning

def render_add():
    st.subheader("➕ Add New Learning")

    col1, col2 = st.columns(2)

    with col1:
        text = st.text_area(
            "What did you learn?",
            placeholder="e.g. REST vs GraphQL trade-offs"
        )

    with col2:
        topic = st.text_input("Topic", placeholder="api, backend, db")

    if st.button("Save to Memory"):
        if text.strip():
            add_learning(text, topic or "general")
            st.success("Saved successfully ✅")
        else:
            st.warning("Learning text cannot be empty")