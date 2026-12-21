from dotenv import load_dotenv
load_dotenv()

from langchain_community.utilities import GoogleSerperAPIWrapper    
from langchain.agents import create_agent
from langchain_groq import ChatGroq

llm = ChatGroq(model="openai/gpt-oss-20b")
search = GoogleSerperAPIWrapper()
search.run(" address of TechsSimplus Learning?")

agent = create_agent(
    model= llm,
    tools=[search.run],
    system_prompt = "You are a helpful assistant that can use google search tools to answer questions."
)

while True:
    query = input("User: ")

    if query.lower() in ["exit", "quit", "bye"]:
        print("Exiting the chat. Goodbye!")
        break

    response= agent.invoke({"messages":[{"role":"user","content":query}]})
    print(response["messages"][-1].content)