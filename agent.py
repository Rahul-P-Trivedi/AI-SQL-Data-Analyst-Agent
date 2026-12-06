from langchain_community.utilities import SQLDatabase
from langchain.agents import create_sql_agent
from langchain_community.agent_toolkits import SQLDatabaseToolkit
from langchain_groq import ChatGroq

def create_agent(engine):
    db = SQLDatabase(engine)

    llm = ChatGroq(
        groq_api_key="YOUR_GROQ_API_KEY",
        model="llama3-8b-8192"
    )

    toolkit = SQLDatabaseToolkit(db=db, llm=llm)

    agent = create_sql_agent(
        llm=llm,
        toolkit=toolkit,
        verbose=True
    )

    return agent