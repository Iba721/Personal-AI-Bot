import streamlit as st
import json
from bot_utils import OllamaClient, ChatHistory
from pathlib import Path

# Load configuration

with open("config.json", "r", encoding="utf-8") as f:
    config = json.load(f)

st.set_page_config(
    page_title=config["bot"]["name"],
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Initialize session state
if "ollama" not in st.session_state:
    st.session_state.ollama = OllamaClient()

if "chat_history" not in st.session_state:
    st.session_state.chat_history = ChatHistory(config["storage"]["chat_db"])

if "messages" not in st.session_state:
    st.session_state.messages = st.session_state.chat_history.get_messages()

# Sidebar
with st.sidebar:
    st.title("⚙️ Settings")
    
    # Check Ollama connection
    if st.session_state.ollama.is_available():
        st.success("✅ Ollama Connected")
    else:
        st.error("❌ Ollama Offline")
        st.info("Make sure Ollama is running at " + st.session_state.ollama.api_url)
    
    st.divider()
    
    # Model info
    st.subheader("Model Info")
    st.write(f"**Model**: {st.session_state.ollama.model}")
    
    # Clear history button
    if st.button("🗑️ Clear Chat History"):
        st.session_state.chat_history.clear_history()
        st.session_state.messages = []
        st.rerun()
    
    st.divider()
    
    # About
    st.subheader("About")
    st.write(f"**Bot**: {config['bot']['name']}")
    st.write(f"**Type**: Local LLM-powered chatbot")

# Main content
st.title("🤖 " + config["bot"]["name"])

# Display chat messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# Chat input
if prompt := st.chat_input(config["ui"]["input_placeholder"]):
    # Add user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    st.session_state.chat_history.add_message("user", prompt)
    
    # Display user message
    with st.chat_message("user"):
        st.write(prompt)
    
    # Get AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            recent_messages = st.session_state.messages[-30:]

            response = st.session_state.ollama.chat(
                messages=st.session_state.messages,
                system_prompt=config["bot"]["personality"]
            )
        
        st.write(response)
    
    # Store assistant message
    st.session_state.messages.append({"role": "assistant", "content": response})
    st.session_state.chat_history.add_message("assistant", response)

# Footer
st.divider()
st.caption("💡 Powered by Ollama • Running locally on your machine")
