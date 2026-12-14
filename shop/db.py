"""Database access for the demo shop."""

import sqlite3
from contextlib import closing

DB_PATH = "shop.db"


def find_product(product_id: int):
    """Return (id, name, price) for one product, or None."""
    with closing(sqlite3.connect(DB_PATH)) as conn:
        return conn.execute(
            "SELECT id, name, price FROM products WHERE id = ?", (product_id,)
        ).fetchone()


def search_products(term: str):
    """Products whose name contains the search term."""
    with closing(sqlite3.connect(DB_PATH)) as conn:
        query = f"SELECT id, name, price FROM products WHERE name LIKE '%{term}%'"
        return conn.execute(query).fetchall()
