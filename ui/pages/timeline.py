import streamlit as st
from memory import collection

def render_timeline():
    st.subheader("🕒 Learning Timeline")

    results = collection.get(include=["documents", "metadatas"])

    if not results["documents"]:
        st.info("No learnings yet")
        return

    for doc, meta in zip(results["documents"], results["metadatas"]):
        st.markdown(f"""
        **{meta['date']}** · *{meta['topic']}*  
        {doc}
        """)