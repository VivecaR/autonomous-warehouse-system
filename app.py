import streamlit as st
from crew_setup import create_warehouse_crew
import streamlit as st
import pandas as pd
from crew_setup import create_warehouse_crew
st.set_page_config(
    page_title="AI Warehouse Manager",
    page_icon="📦",
    layout="wide"
)

st.title("📦 Agentic AI Warehouse System")
st.write("Warehouse Management using CrewAI + RAG")

order_id = st.text_input("Order ID", "ORD-2024-001")
customer = st.text_input("Customer Name", "Alice Johnson")

item = st.text_input("Item", "Wireless Headphones")
quantity = st.number_input(
    "Quantity",
    min_value=1,
    value=2
)

if st.button("Process Order"):

    order = {
        "order_id": order_id,
        "customer": customer,
        "item": item,
        "quantity": quantity
    }

    with st.spinner("Agents are working..."):

        crew = create_warehouse_crew(order)
        result = crew.kickoff()

    st.success("Order Processed Successfully")
    st.write(result)

    import pandas as pd

import os

csv_path = os.path.join(os.path.dirname(__file__), "data/inventory.csv")

if os.path.exists(csv_path):
    df = pd.read_csv(csv_path)
    st.dataframe(df)
else:
    st.error(f"CSV file not found: {csv_path}")

st.subheader("Current Inventory")
st.dataframe(df)

search = st.text_input("Search Inventory")

if search:
    filtered = df[
        df["name"].str.contains(
            search,
            case=False
        )
    ]
    st.dataframe(filtered)

    st.metric(
    "Available Quantity",
    45
)

st.metric(
    "Warehouse Location",
    "Shelf-A3"
)

tab1, tab2 = st.tabs([
    "Order Processing",
    "Inventory"
])

with tab1:
    st.write("Process Orders")

with tab2:
    st.dataframe(df)

    import os

st.write("Current directory:", os.getcwd())
st.write("Files:", os.listdir())