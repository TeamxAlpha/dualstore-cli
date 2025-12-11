import psycopg2
from psycopg2.extras import RealDictCursor

class PostgresClient:
    def __init__(self):
        self.conn = psycopg2.connect(
            host="localhost",
            database="dualstore",
            user="postgres",
            password="root"
        )

    def create_customer(self, name, email):
        with self.conn.cursor() as cur:
            cur.execute(
                "INSERT INTO customers (name, email) VALUES (%s, %s) RETURNING id",
                (name, email)
            )
            self.conn.commit()
            return cur.fetchone()

    def list_customers(self):
        with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute("SELECT * FROM customers")
            return cur.fetchall()

    def complex_query(self):
        query = """
        SELECT c.id, c.name, COUNT(o.id) AS order_count
        FROM customers c
        LEFT JOIN orders o ON c.id = o.customer_id
        GROUP BY c.id
        HAVING COUNT(o.id) > 5;
        """
        with self.conn.cursor(cursor_factory=RealDictCursor) as cur:
            cur.execute(query)
            return cur.fetchall()
    def update_customer_email(self, customer_id, new_email):
        with self.conn.cursor() as cur:
            cur.execute(
                "UPDATE customers SET email = %s WHERE id = %s",
                (new_email, customer_id)
            )
            self.conn.commit()

    def delete_customer(self, customer_id):
        with self.conn.cursor() as cur:
            cur.execute("DELETE FROM customers WHERE id = %s", (customer_id,))
            self.conn.commit()
