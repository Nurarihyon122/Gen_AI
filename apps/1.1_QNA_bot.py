from dotenv import load_dotenv
load_dotenv()

from langchain_google_genai import ChatGoogleGenerativeAI
llm = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

import streamlit as st

st.title("Q&A Bot")
st.markdown("A simple Q&A bot")

query = st.chat_input("Ask me anything...")



if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    if message["role"] == "user":
        st.chat_message("user").markdown(message["content"])
    else:
        st.chat_message("AI").markdown(message["content"])

if query :
    response =llm.invoke(query)
    st.chat_message("user").markdown(query)
    st.session_state.messages.append({"role": "user", "content": query})
    st.chat_message("AI").markdown(response.text)
    st.session_state.messages.append({"role": "AI", "content": response.text})




