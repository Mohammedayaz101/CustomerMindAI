
import os
from dotenv import load_dotenv
from hindsight_client import Hindsight

load_dotenv()


def get_client():
    return Hindsight(
        base_url=os.environ["HINDSIGHT_BASE_URL"],
        api_key=os.environ["HINDSIGHT_API_KEY"]
    )


def create_memory_bank(customer_id):

    bank_id = f"customermind-{customer_id}"

    with get_client() as client:
        client.create_bank(
            bank_id=bank_id,
            name=f"Customer {customer_id}"
        )

    return bank_id


def store_memory(bank_id, content):

    with get_client() as client:
        client.retain(
            bank_id=bank_id,
            content=content
        )


def recall_memory(bank_id, query):

    with get_client() as client:
        result = client.recall(
            bank_id=bank_id,
            query=query
        )

        return "\n".join(
            item.text for item in result.results
        )


if __name__ == "__main__":

    bank_id = create_memory_bank("C101")

    print("Memory bank created successfully!")

    store_memory(
        bank_id,
        "Customer C101 complained about a delayed delivery."
    )

    print("Memory stored successfully!")

    memories = recall_memory(
        bank_id,
        "What was the customer's previous complaint?"
    )

    print("Recalled memories:")
    print(memories)
