import warnings
warnings.filterwarnings("ignore")

import streamlit as st
from llm_providers import run_llm

st.set_page_config(page_title="My first AI Chat assistant", page_icon="🤖")
st.title("🤖My first AI Chat assistant")
options =  st.selectbox("Select model", ["openai:gpt-4o", "gemini:gemini-2.5-flash", "ollama:llama3"])



# initiate chat history
if "history" not in st.session_state:
    st.session_state["history"] = [{"role": "assistant", "content": "Hello! How can I assist you today?"}]

# display chat history
for message in st.session_state["history"]:
   st.chat_message(message["role"]).markdown(message["content"])


# User Input

if prompt := st.chat_input("Type your message here..."):
    #add user message
    st.session_state["history"].append({"role": "user", "content": prompt})
    st.chat_message("user").markdown(prompt)

    reply = run_llm(st.session_state["history"])

    #add assistant reponse to memory
    st.session_state["history"].append({"role": "assistant", "content": reply})
    st.chat_message("assistant").markdown(reply)

if st.button("Reset History♻️"):
    st.session_state["history"] = [{"role": "assistant", "content": "Hello! How can I assist you today?"}]
    st.rerun()
