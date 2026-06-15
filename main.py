# main.py
from dotenv import load_dotenv
from rag.build_index import build_inventory_index
from crew_setup import create_warehouse_crew
import os, pathlib
import time


load_dotenv()
def main():
# Step 1: Build RAG index if it does not exist yet
  if not pathlib.Path('rag/inventory.index').exists():
    print('Building inventory RAG index for the first time...')
build_inventory_index()
# Step 2: Simulate an incoming order
order = {
'order_id': 'ORD-2024-001',
'item_name': 'Wireless Headphones',
'quantity': 2,
'customer': 'Alice Johnson',
}
print(f"\n{'='*60}")
print(f"Processing Order: {order['order_id']}")
print(f"Item: {order['quantity']}x {order['item_name']}")
print(f"Customer: {order['customer']}")
print(f"{'='*60}\n")
# Step 3: Create and run the CrewAI crew
crew = create_warehouse_crew(order)
result = crew.kickoff()
time.sleep(3)
# Step 4: Display results
print(f"\n{'='*60}")
print('ORDER FULFILLMENT COMPLETE')
print(f"{'='*60}")
print(result)
if __name__ == '__main__':
 main()