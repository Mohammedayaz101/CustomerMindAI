
import streamlit as st

from agent import customer_support_agent
from database import (
    initialize_database,
    get_customer,
    get_customer_orders
)
from memory import (
    create_memory_bank,
    recall_memory
)

# Page configuration
st.set_page_config(
    page_title="CustomerMind AI",
    page_icon="🤖",
    layout="wide"
)

initialize_database()

# Application styling
st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
    }

    div[data-testid="stMetric"] {
        border: 1px solid #80808040;
        padding: 15px;
        border-radius: 12px;
    }

    .stChatMessage {
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)

# Session state
if "messages" not in st.session_state:
    st.session_state.messages = []

if "total_messages" not in st.session_state:
    st.session_state.total_messages = 0

# Sidebar
with st.sidebar:

    st.title("CustomerMind AI")
    st.caption("Intelligent Customer Support")

    st.divider()

    customer_id = st.selectbox(
        "Select Demo Customer",
        ["C101", "C102", "C103"]
    )

    # Clear chat when switching customers
    if st.session_state.get("active_customer") != customer_id:
        st.session_state.messages = []
        st.session_state.active_customer = customer_id

    customer = get_customer(customer_id)
    orders = get_customer_orders(customer_id)

    st.subheader("Customer Profile")

    st.write("**Name:**", customer["name"])
    st.write("**Customer ID:**", customer_id)
    st.write("**Email:**", customer["email"])
    st.write("**Membership:**", customer["membership"])

    st.divider()

    if st.button(
        "New Conversation",
        use_container_width=True
    ):
        st.session_state.messages = []
        st.rerun()

    st.caption(
        "Starting a new conversation clears "
        "the chat, but preserves Hindsight memory."
    )

    st.divider()

    st.subheader("AI Configuration")

    use_memory = st.toggle(
        "Enable Hindsight Memory",
        value=True
    )

    if use_memory:
        st.success("Long-term memory enabled")
    else:
        st.warning("Long-term memory disabled")

    st.divider()

    st.subheader("Technology")

    st.write("AI Engine: Groq")
    st.write("Memory: Hindsight Cloud")
    st.write("Database: SQLite")
    st.write("Frontend: Streamlit")

    st.divider()
    st.caption("Hackathon Prototype | v1.0")


# Main header
st.title("🤖 CustomerMind AI")

st.caption(
    "Customer support that remembers, "
    "understands and personalizes."
)

# Dashboard metrics
col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric("Customer", customer_id)

with col2:
    st.metric("Total Orders", len(orders))

with col3:
    delayed = sum(
        order["status"] == "Delayed"
        for order in orders
    )
    st.metric("Delayed Orders", delayed)

with col4:
    st.metric(
        "Session Messages",
        st.session_state.total_messages
    )

st.divider()

# Main tabs
chat_tab, orders_tab, memory_tab = st.tabs([
    "💬 AI Support",
    "📦 My Orders",
    "🧠 AI Memory"
])

# Chat interface
with chat_tab:

    st.subheader("Customer Support Assistant")

    if not st.session_state.messages:

        with st.chat_message("assistant"):

            st.write(
                f"Hello, {customer['name']}! "
                "I'm your CustomerMind AI assistant. "
                "How can I help you today?"
            )

    for message in st.session_state.messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    prompt = st.chat_input(
        "Ask about your orders or previous complaints..."
    )

    if prompt:

        st.session_state.messages.append({
            "role": "user",
            "content": prompt
        })

        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):

            with st.spinner(
                "Retrieving memories and analyzing request..."
            ):

                try:

                    response = customer_support_agent(
                        customer_id,
                        prompt,
                        use_memory=use_memory
                    )

                    st.markdown(response)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": response
                    })

                    st.session_state.total_messages += 1

                    st.rerun()

                except Exception as e:

                    st.error(
                        f"Unable to process request: {e}"
                    )


# Customer orders
with orders_tab:

    st.subheader("Your Orders")

    if orders:

        st.dataframe(
            orders,
            use_container_width=True,
            hide_index=True
        )

        for order in orders:

            with st.expander(
                f"{order['order_id']} - {order['product']}"
            ):

                st.write("Product:", order["product"])
                st.write("Status:", order["status"])

                st.write(
                    "Expected Delivery:",
                    order["delivery_date"]
                )

                st.write(
                    f"Amount: ₹{order['amount']:,.2f}"
                )

    else:
        st.info("No orders found.")


# Hindsight memory inspection
with memory_tab:

    st.subheader("Long-Term Customer Memory")

    st.write(
        "Explore what the AI agent remembers "
        "about previous customer interactions."
    )

    memory_query = st.text_input(
        "Search customer memories",
        value="Previous complaints and customer preferences"
    )

    if st.button("Retrieve Memories"):

        with st.spinner("Searching Hindsight Cloud..."):

            try:

                bank_id = create_memory_bank(customer_id)

                memories = recall_memory(
                    bank_id,
                    memory_query
                )

                if memories:

                    st.success(
                        "Relevant memories retrieved."
                    )

                    st.text_area(
                        "Retrieved Memories",
                        value=memories,
                        height=300,
                        disabled=True
                    )

                else:
                    st.info("No relevant memories found.")

            except Exception as e:
                st.error(f"Memory retrieval error: {e}")

    st.info(
        "Hindsight stores customer memories independently "
        "of the current chat session."
    )

st.divider()

st.caption(
    "CustomerMind AI | Powered by Groq, "
    "Hindsight and Streamlit"
)
