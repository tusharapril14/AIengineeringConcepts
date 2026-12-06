import time

import streamlit as st


st.set_page_config(page_title="Chat UI", page_icon=":robot_face:",layout="wide")
st.header("Chat UI")
st.write("This is a simple chat UI built with Streamlit. we will be using it to interact with a language model.")


if "chat_log" not in st.session_state:
    st.session_state.chat_log = []

for entry in st.session_state.chat_log:
    with st.chat_message(entry["role"]):
        st.write(entry["content"])

prompt = st.chat_input("Type your message here...")
if prompt:
    st.session_state.chat_log.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.write(prompt)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            time.sleep(2)  # Simulate a delay for the model's response
            # For demonstration purposes, we'll just echo the user's message
            st.session_state.chat_log.append({"role": "assistant", "content": f"Dummy Response to: {prompt}"})
            st.write(f"Dummy Response to: {prompt}")
