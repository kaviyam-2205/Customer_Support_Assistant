import sqlite3
import os
import sys

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from config import DB_PATH

def create_database():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Customers table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            phone TEXT,
            plan TEXT,
            status TEXT,
            joined_date TEXT
        )
    ''')

    # Orders table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS orders (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER,
            product TEXT,
            amount REAL,
            status TEXT,
            order_date TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(id)
        )
    ''')

    # Tickets table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tickets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_id INTEGER,
            issue TEXT,
            priority TEXT,
            status TEXT,
            created_date TEXT,
            FOREIGN KEY (customer_id) REFERENCES customers(id)
        )
    ''')

    # Sample customers
    customers = [
        ("Alice Johnson", "alice@email.com", "9876543210", "Premium", "Active", "2023-01-15"),
        ("Bob Smith", "bob@email.com", "9123456780", "Basic", "Active", "2023-03-22"),
        ("Carol White", "carol@email.com", "9988776655", "Premium", "Inactive", "2022-11-10"),
        ("David Brown", "david@email.com", "9001122334", "Standard", "Active", "2024-01-05"),
        ("Eva Green", "eva@email.com", "9445566778", "Basic", "Active", "2023-07-19"),
    ]

    cursor.executemany('''
        INSERT OR IGNORE INTO customers (name, email, phone, plan, status, joined_date)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', customers)

    # Sample orders
    orders = [
        (1, "Laptop Pro X", 1299.99, "Delivered", "2024-01-10"),
        (1, "Wireless Mouse", 29.99, "Delivered", "2024-02-05"),
        (2, "USB Hub", 49.99, "Shipped", "2024-03-01"),
        (3, "Monitor 4K", 399.99, "Cancelled", "2024-01-20"),
        (4, "Keyboard Mech", 89.99, "Delivered", "2024-02-28"),
        (5, "Webcam HD", 69.99, "Processing", "2024-03-10"),
    ]

    cursor.executemany('''
        INSERT OR IGNORE INTO orders (customer_id, product, amount, status, order_date)
        VALUES (?, ?, ?, ?, ?)
    ''', orders)

    # Sample tickets
    tickets = [
        (1, "Laptop not turning on", "High", "Open", "2024-03-01"),
        (2, "Wrong item delivered", "Medium", "Resolved", "2024-02-20"),
        (3, "Refund not received", "High", "Open", "2024-02-15"),
        (4, "Need invoice copy", "Low", "Resolved", "2024-03-05"),
        (5, "Delivery delayed", "Medium", "Open", "2024-03-12"),
    ]

    cursor.executemany('''
        INSERT OR IGNORE INTO tickets (customer_id, issue, priority, status, created_date)
        VALUES (?, ?, ?, ?, ?)
    ''', tickets)

    conn.commit()
    conn.close()
    print("✅ Database created successfully!")
    print(f"📁 Location: {DB_PATH}")

def verify_database():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM customers")
    print(f"👥 Customers: {cursor.fetchone()[0]}")

    cursor.execute("SELECT COUNT(*) FROM orders")
    print(f"📦 Orders: {cursor.fetchone()[0]}")

    cursor.execute("SELECT COUNT(*) FROM tickets")
    print(f"🎫 Tickets: {cursor.fetchone()[0]}")

    conn.close()

if __name__ == "__main__":
    create_database()
    verify_database()