
import os
import requests
import streamlit as st

API_URL = os.getenv(
    "API_URL", "http://localhost:8000/ask"
)

st.set_page_config(
    page_title="DevOps AI Assistant",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 DevOps AI Assistant")
st.caption("Powered by RAG, Ollama and Llama 3.2")

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.title("DevOps AI")

    if st.button("➕ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.write("Model: Llama 3.2 1B")
    st.write("Vector DB: ChromaDB")
    st.write("Backend: FastAPI")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

        if message.get("sources"):
            st.caption(
                "Sources: " + ", ".join(message["sources"])
            )

if prompt := st.chat_input("Ask anything about DevOps..."):

    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):
            try:
                response = requests.post(
                    API_URL,
                    json={"question": prompt},
                    timeout=300
                )

                response.raise_for_status()
                result = response.json()

                answer = result["answer"]
                sources = result.get("sources", [])

                st.markdown(answer)

                if sources:
                    st.caption(
                        "Sources: " + ", ".join(sources)
                    )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except requests.RequestException as error:
                st.error(f"Request failed: {error}")
