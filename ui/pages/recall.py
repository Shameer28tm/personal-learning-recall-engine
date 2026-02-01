import streamlit as st
from recall import recall_learning

def render_recall():
    st.subheader("🔍 Recall Your Learning")

    query = st.text_input(
        "Ask your memory",
        placeholder="What did I learn about APIs?"
    )

    col1, col2 = st.columns([1, 3])

    with col1:
        k = st.slider("Results", 1, 10, 5)

    if st.button("Recall"):
        results = recall_learning(query, k=k)

        if results:
            st.markdown("### Results")
            for r in results:
                st.write("•", r)
        else:
            st.info("No related learnings found yet")