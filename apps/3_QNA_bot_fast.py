from dotenv import load_dotenv
load_dotenv()

from langchain_community.utilities import GoogleSerperAPIWrapper
from langchain.agents import create_agent
from langchain_groq import ChatGroq
import streamlit as st
from langgraph.checkpoint.memory import InMemorySaver 

llm = ChatGroq(model="openai/gpt-oss-20b", streaming= True)
search = GoogleSerperAPIWrapper()



if "memory" not in st.session_state:
    st.session_state.memory = InMemorySaver()
    st.session_state.history = []
    

        

agent = create_agent(
    model= llm,
    tools=[search.run],
    system_prompt = "You are a helpful assistant that can use google search tools to answer questions.",
    checkpointer = st.session_state.memory
)

# Build the Streamlit interface

st.subheader("Q&A Bot - Chat Faster Than ChatGPT")

for message in st.session_state.history:
    if message["role"] == "user":
        st.chat_message("user").markdown(message["content"])
    else:
        st.chat_message("AI").markdown(message["content"])


query = st.chat_input("Ask a question:", key="query")

if query:
    
    st.chat_message("user").markdown(query)
    st.session_state.history.append(({"role": "user", "content": query}))
    response = agent.stream(
        {"messages":[{"role":"user","content":query}]},
        {"configurable": {"thread_id": 1}},
        stream_mode = "messages"
    )

    ai_container = st.chat_message("AI")
    with ai_container:
        space = st.empty()
        message= ""

    for chunk in response:
        message = message +chunk[0].content
        space.markdown(message + " ")

    
   
        st.session_state.history.append(({"role": "AI", "content": message}))

