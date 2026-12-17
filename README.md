
# CustomerMind AI

### Customer support that remembers.

CustomerMind AI is an intelligent customer support
agent powered by persistent AI memory. Unlike
traditional stateless chatbots, it remembers
previous customer interactions, complaints,
and preferences across conversations.

## Problem Statement

Traditional customer support systems often lose
historical context, forcing customers to repeat
their complaints and preferences.

## Solution

CustomerMind AI integrates Hindsight Cloud with
a large language model and a business database
to deliver personalized customer assistance.

## Features

- AI-powered customer support
- Persistent long-term memory
- Customer-specific memory banks
- Customer profile management
- Order tracking
- Historical complaint retrieval
- Personalized recommendations
- Memory-enabled vs memory-disabled comparison
- Interactive memory inspection dashboard

## Technology Stack

- Python
- Streamlit
- Groq
- Hindsight Cloud
- SQLite
- Git and GitHub

## Architecture

Customer Request
    -> Python AI Agent
    -> Hindsight Memory Retrieval
    -> SQLite Business Database
    -> Groq LLM
    -> Personalized Response
    -> Hindsight Memory Retention

## Installation

1. Clone the repository.
2. Create a Python virtual environment.
3. Install dependencies:

   pip install -r requirements.txt

4. Create a .env file using .env.example.
5. Configure Hindsight and Groq API credentials.
6. Run the application:

   python -m streamlit run app.py

## Hindsight Integration

Hindsight is used to retain customer interactions
and retrieve relevant historical information.

Separate memory banks are maintained for each
demo customer.

The application includes a memory toggle to
demonstrate the difference between stateless
and memory-enabled AI assistance.

## Future Improvements

- Secure customer authentication
- Automated support ticket management
- Human agent escalation
- Real e-commerce API integration
- Customer sentiment analysis
- Support analytics dashboard

## Disclaimer

This is a hackathon prototype using simulated
customer and order data.
