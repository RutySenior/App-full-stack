import pymysql
import os
from dotenv import load_dotenv

load_dotenv()

class TaskDatabase:
    def __init__(self):
        self.host = os.getenv('DB_HOST')
        self.user = os.getenv('DB_USER')
        self.password = os.getenv('DB_PASSWORD')
        self.port = int(os.getenv('DB_PORT'))
        self.db = os.getenv('DB_NAME')

    def get_connection(self):
        return pymysql.connect(
            host=self.host,
            user=self.user,
            password=self.password,
            port=self.port,
            db=self.db,
            cursorclass=pymysql.cursors.DictCursor
        )
    
    def create_task(self, title):
        with pymysql.connect(**self.conn_params) as conn:
            with conn.cursor() as cur:
                # Qui inseriamo il titolo e il valore booleano False
                cur.execute("INSERT INTO tasks (title, completed) VALUES (%s, %s)", (title, False))
            conn.commit()

    def get_all_tasks(self):
        with self.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM tasks")
                return cursor.fetchall()

    def add_task(self, title):
        with self.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute("INSERT INTO tasks (title) VALUES (%s)", (title,))
            conn.commit()

    def delete_task(self, task_id):
        with self.get_connection() as conn:
            with conn.cursor() as cursor:
                cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
            conn.commit()