from dotenv import load_dotenv
load_dotenv()

from langchain_community.utilities import GoogleSerperAPIWrapper    
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver as memory

llm = ChatGroq(model="openai/gpt-oss-120b")
search = GoogleSerperAPIWrapper()
memory = memory()

agent = create_agent(
    model= llm,
    tools=[search.run],
    system_prompt = "You are a helpful assistant that can use google search tools to answer questions.",
    checkpointer = memory
)

while True:
    query = input("User: ")

    if query.lower() in ["exit", "quit", "bye"]:
        print("Exiting the chat. Goodbye!")
        break

    response= agent.invoke(
        {"messages":[{"role":"user","content":query}]},
        {"configurable": {"thread_id": 1}}
                           
    )
    print(response["messages"][-1].content)