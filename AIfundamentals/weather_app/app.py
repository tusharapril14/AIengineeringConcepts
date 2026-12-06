import sys
from pathlib import Path

import streamlit as st

st.set_page_config(page_title="Weather Agent", page_icon="🌤️")

app_directory = Path(__file__).resolve().parent
if str(app_directory) not in sys.path:
    sys.path.insert(0, str(app_directory))

from weather_agent.agent import run_agent_turn
from weather_agent.prompts import build_greeting_prompt, build_system_prompt
from weather_agent.client import get_client

if "messages" not in st.session_state:
    st.session_state.messages = []

with st.sidebar:
    st.header("Weather Agent")
    st.markdown(build_greeting_prompt())

    st.divider()

    st.header("Provider")
    try:
        client, model, provider = get_client()
        st.success(f"Using **{provider.name}** as the weather provider.")
    except Exception as e:
        st.error(f"Error loading provider: {e}")

    st.divider()

    st.subheader("Jinja System Prompt")
    st.caption("This is the system prompt used to instruct the model on how to respond to user queries.")
    with st.expander("View System Prompt", expanded=False):
        st.code(build_system_prompt(), language="markdown")

    st.divider()
    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

st.title("Weather Agent")
st.caption("Ask about the current weather in one or more cities.")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("What is the weather in London?")

if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Checking the weather..."):
            try:
                answer = run_agent_turn(st.session_state.messages)
                st.markdown(answer)
            except Exception as error:
                answer = f"I couldn't complete that request: {error}"
                st.error(answer)
                st.session_state.messages.append(
                    {"role": "assistant", "content": answer}
                )
