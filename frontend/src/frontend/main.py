import streamlit as st
import requests
import os
from dotenv import load_dotenv
BASE_URL=  os.getenv("API_URL", "http://localhost:8000")

def query_agent(prompt : str,tools: list)-> str:
    url = f"{BASE_URL}/ask"
    payload = {
        "prompt": prompt,
        "tools": tools  
    }
    response = requests.post(url, json=payload, timeout=30)
    return response.json()['answer']


st.set_page_config(page_title="Simple Agent", page_icon="💬")
st.title("Simple Agent")

if "messages" not in st.session_state:
    st.session_state.messages = []

TOOLS = ["weather", "power"]
selected_tools = st.multiselect(
    "Tools",
    options=TOOLS,
    key="selected_tools",
)

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

if prompt := st.chat_input("Type a message"):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.write(prompt)
    response = query_agent(prompt,selected_tools)
    st.session_state.messages.append({"role": "assistant", "content": response})

    with st.chat_message("assistant"):
        st.write(response)

