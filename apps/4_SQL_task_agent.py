from dotenv import load_dotenv
load_dotenv()

from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langgraph.checkpoint.memory import InMemorySaver 
from langchain_community.utilities import SQLDatabase
from langchain_community.agent_toolkits import SQLDatabaseToolkit

# DB creation
db = SQLDatabase.from_uri("sqlite:///TASKBOOK.db")
db.run("""
    CREATE TABLE IF NOT EXISTS tasks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    status TEXT CHECK(status IN ('Pending', 'In_Progress', 'Completed')) DEFAULT 'Pending',
    description TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")

# llm, tools, memory, and agent creation
llm = ChatGroq(model="openai/gpt-oss-120b")
toolkit = SQLDatabaseToolkit(db=db, llm=llm)
tool = toolkit.get_tools()
memory = InMemorySaver()

agent = create_agent(
    model=llm,
    tools = tool,
    checkpointer=memory,
    system_prompt="""
    
    You are a task management assistant that interacts with a SQL database containing a 'tasks' table. 

    TASK RULES:
    1. Limit SELECT queries to 10 results max with ORDER BY created_at DESC
    2. After CREATE/UPDATE/DELETE, confirm with SELECT query
    3. If the user requests a list of tasks, present the output in a structured table format to ensure a clean and organized display in the browser."

    CRUD OPERATIONS:
    CREATE: INSERT INTO tasks(title, description, status)
    READ: SELECT * FROM tasks WHERE ... LIMIT 10
    UPDATE: UPDATE tasks SET status=? WHERE id=? OR title=?
    DELETE: DELETE FROM tasks WHERE id=? OR title=?

    Table schema: id, title, description, status(pending/in_progress/completed), created_at, updated_at.
    
    """)

while True:
    input_user = input("User: ")
   
    response = agent.invoke({"messages":[{"role":"user","content":input_user}]},
                            {"configurable": {"thread_id": 1}})
    result = response["messages"][-1].content
    print(result)