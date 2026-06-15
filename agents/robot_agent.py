# agents/robot_agent.py
from crewai import Agent
from crewai_tools import tool
from langchain_openai import ChatOpenAI
import os, random
from dotenv import load_dotenv


load_dotenv()

llm = ChatOpenAI(
    model="llama-3.1-8b-instant",
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1",
    temperature=0.1
)
# Simulated robot status database
ROBOTS = {
    'R1': {'status': 'idle', 'battery': 92, 'location': 'Base'},
    'R2': {'status': 'busy', 'battery': 45, 'location': 'Shelf-B7'},
    'R3': {'status': 'idle', 'battery': 78, 'location': 'Base'},
    'R4': {'status': 'charging', 'battery': 20, 'location': 'Charger'},
}

@tool('check_robot_availability')
def check_robot_availability(task: str) -> str:
    """
    Checks for available robots and returns the best one.
    An available robot is idle and has more than 30% battery.
    The best robot is the one with the highest battery level.
    """
    print(f"Checking robot availability for task: {task}")
    available = {
        rid: info for rid, info in ROBOTS.items()
        if info['status'] == 'idle' and info['battery'] > 30
    }

    if not available:
        return 'No robots available right now. Please wait.'

    # Find the robot with the highest battery
    best = max(available, key=lambda r: available[r]['battery'])

    return (f'Best robot: {best} | '
            f'Battery: {available[best]["battery"]}% | '
            f'Location: {available[best]["location"]}')

robot_agent = Agent(
    role='Robot Fleet Manager',
    goal=('Select the best available robot for each pick task, '
          'monitor robot health, and coordinate robot assignments.'),
    backstory=('You manage a fleet of warehouse robots. You always '
               'choose the robot with the best battery and nearest '
               'position to minimise travel time.'),
    llm=llm,
    tools=[check_robot_availability],
    verbose=False,
    max_iter=10
)