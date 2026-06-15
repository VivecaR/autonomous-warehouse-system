# crew_setup.py (Part 1 — imports and Task definitions)
from crewai import Crew, Process, Task
from agents.task_manager import task_manager_agent
from agents.inventory_agent import inventory_agent
from agents.robot_agent import robot_agent
from agents.path_planner import path_planning_agent

def create_warehouse_crew(order: dict) -> Crew:
    # Task 1: Validate & Decompose
    task_validate = Task(
        description=f"""
Validate order {order['order_id']}
for {order['quantity']} x {order['item']}
for customer {order['customer']}
""",
        agent=task_manager_agent,
        expected_output='Validated order summary and fulfillment plan.'
    )

    # Task 2: Inventory Lookup
    task_inventory = Task(
        description=f"Find {order['item']} in inventory, "
                    f"verify {order['quantity']} units available.",
        agent=inventory_agent,
        expected_output='Item location and confirmed stock reservation.'
    )

    # Task 3: Robot Assignment
    task_robot = Task(
        description=f"Find best robot to pick {order['item']}",
        agent=robot_agent,
        expected_output='Assigned robot ID with battery and location.'
    )

    # Task 4: Path Planning
    task_path = Task(
        description="Calculate optimal collision-free path for the robot.",
        agent=path_planning_agent,
        expected_output='Step-by-step navigation route for the robot.'
    )

    # Assemble the Crew
    crew = Crew(
        agents=[task_manager_agent, inventory_agent,
                robot_agent, path_planning_agent],
        tasks=[task_validate, task_inventory, task_robot, task_path],
        process=Process.sequential,  # Tasks run in order
        verbose=True
    )
    return crew