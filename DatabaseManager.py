import sqlite3

class DatabaseManager:
    def __init__(self, db_name="coffee_cart.db"):
        self.conn = sqlite3.connect(db_name)
        self.create_tables()

    def create_tables(self):
        cursor = self.conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS orders (
                            id INTEGER PRIMARY KEY AUTOINCREMENT,
                            product_id INTEGER,
                            customer_name TEXT,
                            total_price REAL,
                            order_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP)''')
        self.conn.commit()

    def save_order(self, product_id, customer_name, total_price):
        cursor = self.conn.cursor()
        cursor.execute("INSERT INTO orders (product_id, customer_name, total_price) VALUES (?, ?, ?)",
                       (product_id, customer_name, total_price))
        self.conn.commit()

    def get_all_orders(self):
        cursor = self.conn.cursor()
        cursor.execute("SELECT * FROM orders ORDER BY order_date DESC")
        return cursor.fetchall()