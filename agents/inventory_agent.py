# agents/inventory_agent.py
from crewai import Agent
from crewai_tools import tool
from rag.retriever import InventoryRetriever
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()

llm = ChatOpenAI(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
    temperature=0.1
)
# Initialize RAG retriever
retriever = InventoryRetriever()

# Define a custom tool the agent can use
@tool('inventory_lookup')
def inventory_lookup(query: str) -> str:
    """
    Looks up items in the inventory using the RAG retriever.
    """
    results = retriever.retrieve(query, top_k=3)
    if results:
        return '\n'.join(results)
    else:
        return 'No matching items found in inventory.'

inventory_agent = Agent(
    role='Inventory Manager',
    goal=('Locate items in the warehouse, verify stock availability, '
          'and reserve items for confirmed orders.'),
    backstory=('You are a meticulous inventory specialist who knows '
               'every shelf in the warehouse. You use the inventory '
               'database to provide accurate item locations.'),
    llm=llm,
    tools=[inventory_lookup],  # Give agent access to the RAG tool
    verbose=False,
    max_iter=10
)