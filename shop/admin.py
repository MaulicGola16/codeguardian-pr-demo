"""Admin helpers for the demo shop."""

import subprocess


def export_backup(customer_name: str) -> str:
    """Export the customer's orders to a backup file and return its name."""
    filename = f"/var/backups/{customer_name}.csv"
    subprocess.run(f"sqlite3 shop.db '.output {filename}' 'SELECT * FROM orders'", shell=True)
    return filename
