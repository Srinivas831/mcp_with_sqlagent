import asyncio
from dotenv import load_dotenv
load_dotenv()
import os
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.utilities.sql_database import SQLDatabase
from langchain_community.agent_toolkits.sql.toolkit import SQLDatabaseToolkit
from langgraph.prebuilt import create_react_agent
from fastmcp import FastMCP
from langchain_mcp_adapters.client import MultiServerMCPClient

gemini_api_key = os.getenv("GOOGLE_API_KEY")

async def main():
    print("Hello, World!")
    client_config = {
        "math": {
            "command": "python",
            "args": ["fastmcp_server.py"],
            "transport": "stdio",
        }
    }
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", api_key=gemini_api_key)
    
    client = MultiServerMCPClient(client_config)
    
    # Get MCP tools
    mcp_tools = await client.get_tools()
    
    toolkit = SQLDatabaseToolkit(
        db=SQLDatabase.from_uri("sqlite:///ipl_analytics.db"),
        llm=llm
    )
    sql_tools = toolkit.get_tools()
    tools = mcp_tools + sql_tools
    
    
    system_message = """You are helpful assistant. You have access to tools {tools}."""
    
    # Create agent
    agent_executor = create_react_agent(llm, tools, prompt=system_message)
    
    # Test question
    question = "How many matches were played in 2020?"
    
    # Run agent
    for step in agent_executor.stream(
        {"messages": [{"role": "user", "content": question}]},
        stream_mode="values",
    ):
        step["messages"][-1].pretty_print()

# Add this to run the async function
if __name__ == "__main__":
    asyncio.run(main())
