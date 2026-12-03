import sqlite3
from typing import List, Optional


class CustomerModel:
    @staticmethod
    def get_all(conn: sqlite3.Connection) -> List[sqlite3.Row]:
        return conn.execute(
            "SELECT id, name, email, phone FROM customers ORDER BY id DESC"
        ).fetchall()

    @staticmethod
    def get_by_email(conn: sqlite3.Connection, email: str) -> List[sqlite3.Row]:
        """Búsqueda exacta por email, ignorando mayúsculas y espacios externos."""
        return conn.execute(
            """
            SELECT id, name, email, phone
            FROM customers
            WHERE LOWER(TRIM(email)) = LOWER(TRIM(?))
            ORDER BY id
            """,
            (email.strip(),),
        ).fetchall()

    @staticmethod
    def create(conn: sqlite3.Connection, name: str, email: Optional[str], phone: Optional[str]) -> int:
        if email and CustomerModel.get_by_email(conn, email):
            raise ValueError("Ya existe un cliente registrado con ese email.")
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO customers (name, email, phone) VALUES (?, ?, ?)",
            (name, email, phone),
        )
        conn.commit()
        return cursor.lastrowid

    @staticmethod
    def delete(conn: sqlite3.Connection, customer_id: int) -> bool:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM customers WHERE id = ?", (customer_id,))
        conn.commit()
        return cursor.rowcount > 0
