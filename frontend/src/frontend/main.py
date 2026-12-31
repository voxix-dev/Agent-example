import streamlit as st
import requests
import os
import random
import time
from dotenv import load_dotenv

load_dotenv()
BASE_URL = os.getenv("API_URL", "http://localhost:8000")


def query_agent(prompt: str, tools: list) -> str | None:
    url = f"{BASE_URL}/ask"
    payload = {"prompt": prompt, "tools": tools}
    for attempt in range(10):
        try:
            response = requests.post(url, json=payload, timeout=30)
            response.raise_for_status()
            anwser = response.json()["answer"]
            return anwser
        except (requests.exceptions.RequestException, ValueError):
            if attempt == 9:
                raise
            # sleep between attemts, more delay between attempts based on attemt index
            time.sleep(random.uniform(0, 0.5) + 0.5 * 2 * attempt)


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

if prompt := st.chat_input("Type a message", max_chars=8000):
    st.session_state.messages.append({"role": "user", "content": prompt})

    with st.chat_message("user"):
        st.write(prompt)
    try:
        response = query_agent(prompt, selected_tools)
        st.session_state.messages.append({"role": "assistant", "content": response})

        with st.chat_message("assistant"):
            st.write(response)
    except (requests.exceptions.RequestException, ValueError) as error:
        st.toast(str(error), icon="🚨")
