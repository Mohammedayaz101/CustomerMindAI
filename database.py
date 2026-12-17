
import sqlite3

DB_NAME = "customers.db"


def initialize_database():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customers (
            customer_id TEXT PRIMARY KEY,
            name TEXT,
            email TEXT,
            membership TEXT
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS orders (
            order_id TEXT PRIMARY KEY,
            customer_id TEXT,
            product TEXT,
            status TEXT,
            delivery_date TEXT,
            amount REAL,
            FOREIGN KEY (customer_id)
                REFERENCES customers(customer_id)
        )
    """)

    customers = [
        ("C101", "Ahmed Khan",
         "ahmed@example.com", "Premium"),

        ("C102", "Sarah Ali",
         "sarah@example.com", "Standard"),

        ("C103", "John Smith",
         "john@example.com", "Premium")
    ]

    orders = [
        ("ORD1001", "C101", "Laptop",
         "Delayed", "2026-12-15", 75000),

        ("ORD1002", "C101", "Headphones",
         "Shipped", "2026-12-20", 4500),

        ("ORD1003", "C102", "Smartphone",
         "Delivered", "2026-12-14", 35000),

        ("ORD1004", "C103", "Smartwatch",
         "Processing", "2026-12-22", 12000)
    ]

    cursor.executemany("""
        INSERT OR IGNORE INTO customers
        VALUES (?, ?, ?, ?)
    """, customers)

    cursor.executemany("""
        INSERT OR IGNORE INTO orders
        VALUES (?, ?, ?, ?, ?, ?)
    """, orders)

    conn.commit()
    conn.close()


def get_customer(customer_id):

    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    customer = conn.execute(
        "SELECT * FROM customers WHERE customer_id = ?",
        (customer_id,)
    ).fetchone()

    conn.close()

    return dict(customer) if customer else None


def get_customer_orders(customer_id):

    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row

    orders = conn.execute(
        "SELECT * FROM orders WHERE customer_id = ?",
        (customer_id,)
    ).fetchall()

    conn.close()

    return [dict(order) for order in orders]


if __name__ == "__main__":

    initialize_database()

    print("Database initialized successfully!")

    print("\nCustomer Details:")
    print(get_customer("C101"))

    print("\nCustomer Orders:")
    print(get_customer_orders("C101"))
