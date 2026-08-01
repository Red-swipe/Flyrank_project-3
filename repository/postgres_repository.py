import os

import psycopg2
from dotenv import load_dotenv

load_dotenv()


class PostgresRepository:
    def __init__(self):
        self.dsn = (
            os.getenv("DATABASE_URL")
            or f"host={os.getenv('DB_HOST', 'localhost')} "
            f"port={os.getenv('DB_PORT', '5432')} "
            f"dbname={os.getenv('DB_NAME', 'flyrank')} "
            f"user={os.getenv('DB_USER', 'flyrank_user')} "
            f"password={os.getenv('DB_PASSWORD', 'flyrank_pass')}"
        )

    def _connect(self):
        return psycopg2.connect(self.dsn)

    def _to_dicts(self, cursor):
        columns = [desc[0] for desc in cursor.description]
        return [dict(zip(columns, row)) for row in cursor.fetchall()]

    def health_check(self):
        try:
            conn = self._connect()
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT 1")
                cursor.fetchone()
                return True
            finally:
                conn.close()
        except Exception:
            return False

    def get_all_tasks(self):
        conn = self._connect()
        try:
            cursor = conn.cursor()
            cursor.execute("SELECT id, title, done FROM tasks ORDER BY id")
            return self._to_dicts(cursor)
        finally:
            conn.close()

    def get_task_by_id(self, task_id):
        conn = self._connect()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, title, done FROM tasks WHERE id = %s", (task_id,)
            )
            rows = self._to_dicts(cursor)
            return rows[0] if rows else None
        finally:
            conn.close()

    def create_task(self, title):
        conn = self._connect()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO tasks (title, done) VALUES (%s, 0) "
                "RETURNING id, title, done",
                (title,),
            )
            conn.commit()
            rows = self._to_dicts(cursor)
            return rows[0]
        finally:
            conn.close()

    def update_task(self, task_id, title, done):
        conn = self._connect()
        try:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE tasks SET title = %s, done = %s WHERE id = %s "
                "RETURNING id, title, done",
                (title, done, task_id),
            )
            conn.commit()
            rows = self._to_dicts(cursor)
            return rows[0] if rows else None
        finally:
            conn.close()

    def delete_task(self, task_id):
        conn = self._connect()
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
            conn.commit()
            return cursor.rowcount > 0
        finally:
            conn.close()
