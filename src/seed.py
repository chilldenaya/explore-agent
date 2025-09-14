"""Seed the database.

Authors:
    - Denaya
"""

import random
import sqlite3
from datetime import date, timedelta


def seed_database():
    """Seed the database."""
    conn = sqlite3.connect("expense_tracker.db")
    cur = conn.cursor()

    # Drop tables if they exist
    cur.executescript("""
    DROP TABLE IF EXISTS user_budgets;
    DROP TABLE IF EXISTS expenses;
    DROP TABLE IF EXISTS categories;
    DROP TABLE IF EXISTS users;
    """)

    # Schema
    cur.executescript("""
    CREATE TABLE users (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL
    );

    CREATE TABLE categories (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL UNIQUE,
        description TEXT
    );

    CREATE TABLE expenses (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        amount REAL NOT NULL,
        date DATE NOT NULL,
        category_id INTEGER,
        description TEXT,
        FOREIGN KEY (user_id) REFERENCES users(id),
        FOREIGN KEY (category_id) REFERENCES categories(id)
    );

    CREATE TABLE user_budgets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL,
        amount REAL NOT NULL,
        period_type TEXT NOT NULL CHECK (period_type IN ('daily','weekly','monthly','yearly')),
        period_start_date DATE NOT NULL,
        category_id INTEGER,
        description TEXT,
        FOREIGN KEY (user_id) REFERENCES users(id),
        FOREIGN KEY (category_id) REFERENCES categories(id)
    );
    """)

    # Users
    users = [(1, "Alice"), (2, "Bob")]
    cur.executemany("INSERT INTO users (id, name) VALUES (?, ?)", users)

    # Categories
    categories = [
        (1, "Food", "Meals, snacks, and groceries"),
        (2, "Transport", "Bus, train, fuel, taxi, ride-share"),
        (3, "Entertainment", "Movies, games, events"),
        (4, "Bills", "Utilities, internet, subscriptions"),
        (5, "Shopping", "Clothes, gadgets, personal items"),
    ]
    cur.executemany("INSERT INTO categories (id, name, description) VALUES (?, ?, ?)", categories)

    # Expanded Expenses
    expenses = []
    descriptions = {
        1: ["Lunch", "Groceries", "Dinner with friends", "Coffee", "Snacks"],
        2: ["Bus ticket", "Taxi", "Fuel", "Train ride"],
        3: ["Movie night", "Concert ticket", "Game purchase", "Streaming service"],
        4: ["Electricity bill", "Water bill", "Internet bill", "Phone bill"],
        5: ["Clothes shopping", "Shoes", "New gadget", "Gift purchase"],
    }

    expense_id = 1
    start_date = date(2025, 9, 1)
    end_date = date(2025, 9, 14)

    for user_id in [1, 2]:  # Alice and Bob
        d = start_date
        while d <= end_date:
            # Each day, 1–3 expenses
            for _ in range(random.randint(1, 3)):
                cat_id = random.randint(1, 5)
                amount = round(random.uniform(2, 60), 2)
                desc = random.choice(descriptions[cat_id])
                expenses.append((expense_id, user_id, amount, d.isoformat(), cat_id, desc))
                expense_id += 1
            d += timedelta(days=1)

    cur.executemany(
        "INSERT INTO expenses (id, user_id, amount, date, category_id, description) VALUES (?, ?, ?, ?, ?, ?)", expenses
    )

    # Budgets
    budgets = [
        # Alice
        (1, 1, 25.00, "daily", "2025-09-01", 1, "Daily food budget"),
        (2, 1, 120.00, "weekly", "2025-09-01", None, "Weekly total budget"),
        (3, 1, 450.00, "monthly", "2025-09-01", None, "September monthly budget"),
        (4, 1, 5000.00, "yearly", "2025-01-01", None, "Annual budget for Alice"),
        # Bob
        (5, 2, 35.00, "daily", "2025-09-01", 1, "Groceries & meals"),
        (6, 2, 200.00, "weekly", "2025-09-01", None, "Weekly total budget"),
        (7, 2, 800.00, "monthly", "2025-09-01", None, "September monthly budget"),
        (8, 2, 10000.00, "yearly", "2025-01-01", None, "Annual budget for Bob"),
    ]
    cur.executemany(
        "INSERT INTO user_budgets (id, user_id, amount, period_type, period_start_date, category_id, description) VALUES (?, ?, ?, ?, ?, ?, ?)",
        budgets,
    )

    # Commit
    conn.commit()
    conn.close()
    print("✅ Database seeded with expanded data!")


if __name__ == "__main__":
    seed_database()
