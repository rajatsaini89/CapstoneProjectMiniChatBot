import warnings
warnings.filterwarnings("ignore")

import streamlit as st
from llm_providers_with_runtime_parameters import run_llm_with_runtime_params

st.set_page_config(page_title="My first AI Chat assistant", page_icon="🤖")
st.title("🤖My first AI Chat assistant")
options =  st.sidebar.selectbox("Select model", ["openai:gpt-4o", "gemini:gemini-2.5-flash", "ollama:llama3"])
temperature = st.sidebar.slider("Temperature", 0.0, 2.0, 0.7)
max_tokens = st.sidebar.slider("Max Tokens", 50, 2048, 500)
top_p = st.sidebar.slider("Top P", 0.0, 1.0, 0.95)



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

    reply = run_llm_with_runtime_params(st.session_state["history"],options,temperature, max_tokens, top_p)

    #add assistant reponse to memory
    st.session_state["history"].append({"role": "assistant", "content": reply})
    st.chat_message("assistant").markdown(reply)

if st.button("Reset History♻️"):
    st.session_state["history"] = [{"role": "assistant", "content": "Hello! How can I assist you today?"}]
    st.rerun()
