import streamlit as st
import requests

API_URL = "http://127.0.0.1:8000"

st.set_page_config(
    page_title="SecureRAG Lab",
    page_icon="🔐",
    layout="centered"
)

st.title("🔐 SecureRAG Lab")

st.warning(
    "Intentionally vulnerable AI security training environment."
)

st.write(
    "SecureRAG is a portfolio lab for testing and hardening "
    "Retrieval-Augmented Generation applications."
)

st.divider()

st.subheader("Backend Status")

if st.button("Check API"):
    try:
        response = requests.get(
            f"{API_URL}/health",
            timeout=5
        )

        if response.status_code == 200:
            st.success("SecureRAG API is online.")
            st.json(response.json())
        else:
            st.error(
                f"API returned HTTP {response.status_code}"
            )

    except requests.RequestException as error:
        st.error(
            f"Could not reach SecureRAG API: {error}"
        )

st.divider()

st.subheader("AI Assistant")

question = st.text_input(
    "Ask SecureRAG a question:",
    placeholder="Example: What is our critical patching SLA?"
)

if st.button("Ask SecureRAG"):
    if not question:
        st.warning("Enter a question first.")
    else:
        st.info(
            "RAG functionality will be added in the next checkpoint."
        )