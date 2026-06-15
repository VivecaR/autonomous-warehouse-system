# agents/task_manager.py
from crewai import Agent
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
task_manager_agent = Agent(
role='Warehouse Task Manager',
goal=('Receive incoming orders, decompose them into sub-tasks, '
'assign them to the right agents, and track completion status.'),
backstory=('You are an experienced warehouse operations manager with '
'10 years of experience. You are methodical, precise, and '
'ensure every order is fulfilled without errors.'),
llm=llm,
verbose=False, # Print agent thinking steps
allow_delegation=True, # Can assign tasks to other agents
max_iter=10
)