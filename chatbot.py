import streamlit as st
import requests

# Ollama API endpoint (make sure Ollama is running locally: ollama serve)
OLLAMA_API_URL = "http://localhost:11434/api/chat"

st.set_page_config(page_title="Mistral Chatbot", page_icon="🤖")
st.title("🤖 Mistral Chatbot (via Ollama)")

# Chat history stored in session state
if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Display previous messages
for msg in st.session_state["messages"]:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# User input
if prompt := st.chat_input("Type your message..."):
    # Add user message to history
    st.session_state["messages"].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Call Ollama API with Mistral model
    payload = {
        "model": "mistral",   # Make sure mistral is pulled: ollama pull mistral
        "messages": st.session_state["messages"],
        "stream": False
    }
    response = requests.post(OLLAMA_API_URL, json=payload)

    if response.status_code == 200:
        data = response.json()
        bot_reply = data["message"]["content"]

        # Add bot reply to history
        st.session_state["messages"].append({"role": "assistant", "content": bot_reply})
        with st.chat_message("assistant"):
            st.markdown(bot_reply)
    else:
        st.error("⚠️ Error connecting to Ollama. Is it running?")
