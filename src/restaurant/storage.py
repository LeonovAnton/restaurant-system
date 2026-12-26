"""Локальне сховище замовлень (SQLite)."""
import sqlite3
from decimal import Decimal

from .menu import Dish
from .order import Order

SCHEMA = """
CREATE TABLE IF NOT EXISTS orders (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    table_no INTEGER NOT NULL
);
CREATE TABLE IF NOT EXISTS order_items (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    order_id INTEGER NOT NULL REFERENCES orders(id),
    dish TEXT NOT NULL,
    price TEXT NOT NULL,
    quantity INTEGER NOT NULL,
    comment TEXT NOT NULL
);
"""


class OrderStorage:
    def __init__(self, path: str = "restaurant.db"):
        self._db = sqlite3.connect(path)
        self._db.executescript(SCHEMA)

    def close(self) -> None:
        self._db.close()

    def save(self, order: Order) -> int:
        with self._db:
            order_id = self._db.execute(
                "INSERT INTO orders (table_no) VALUES (?)", (order.table,)
            ).lastrowid
            self._db.executemany(
                "INSERT INTO order_items (order_id, dish, price, quantity, comment)"
                " VALUES (?, ?, ?, ?, ?)",
                [
                    (order_id, i.dish.name, str(i.dish.price), i.quantity, i.comment)
                    for i in order.items
                ],
            )
        return order_id

    def load(self, order_id: int) -> Order:
        row = self._db.execute(
            "SELECT table_no FROM orders WHERE id = ?", (order_id,)
        ).fetchone()
        if row is None:
            raise KeyError(f"Замовлення № {order_id} не знайдено")
        order = Order(table=row[0])
        for name, price, quantity, comment in self._db.execute(
            "SELECT dish, price, quantity, comment FROM order_items"
            " WHERE order_id = ? ORDER BY id",
            (order_id,),
        ):
            order.add(Dish(name, Decimal(price)), quantity, comment)
        return order
