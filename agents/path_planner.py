# agents/path_planner.py
from crewai import Agent
from crewai_tools import tool
from langchain_openai import ChatOpenAI
import os
import re
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
    temperature=0
)

@tool('plan_path')
def plan_path(task_description: str) -> str:
    """
    Calculates a path from a start to a destination location.
    The input is a string that should contain 'from [start] to [destination]'.
    """
    # Use regex to find start and destination
    match = re.search(r'from\s+(.+)\s+to\s+(.+)', task_description)
    if not match:
        return "Invalid task description. Could not find start and destination."

    start, destination = match.groups()

    # Simplified path map (in real life, use A* or Dijkstra algorithm)
    routes = {
        ('Base', 'Shelf-A3'): 'Go North 10m -> Turn Left -> Go West 5m',
        ('Base', 'Shelf-B7'): 'Go North 10m -> Turn Right -> Go East 8m',
        ('Base', 'Shelf-C1'): 'Go North 15m -> Go Straight 3m',
        ('Base', 'Shelf-D4'): 'Go East 5m -> Go North 12m',
    }
    key = (start.strip(), destination.strip())
    if key in routes:
        return f'Path: {routes[key]} | Estimated time: 45 seconds'
    return f'Generic path: Navigate from {start} to {destination} avoiding obstacles'

path_planning_agent = Agent(
    role='Path Planning Specialist',
    goal=('Calculate optimal, collision-free routes for robots '
          'from their current position to the target shelf.'),
    backstory=('You are an expert in robotics navigation. '
               'You compute the safest and shortest paths '
               'to maximise throughput and avoid collisions.'),
    llm=llm,
    tools=[plan_path],
    verbose=False,
    max_iter=10
)