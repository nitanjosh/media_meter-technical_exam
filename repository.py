from db import get_db_connection
from models import Task, Priority, Status

class TaskRepository:
    # ------------- LIST TASKS -------------
    def list(self):
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            cursor.execute("SELECT * FROM tasks")
            rows = cursor.fetchall()
            conn.close()

            tasks = []
            for row in rows:
                tasks.append(Task(
                    id=row['id'],
                    title=row['title'],
                    description=row['description'],
                    due_date=row['due_date'],
                    priority=Priority(row['priority']),
                    status=Status(row['status']),
                    created_at=row['created_at']
                ))
            return tasks
        except Exception as e:
            print(f"[Error] Listing tasks from DB failed: {e}")
            return []

    # ------------- ADD TASK -------------
    def add_task(self, task: Task):
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            sql = """INSERT INTO tasks (title, description, due_date, priority, status, created_at)
                     VALUES (%s, %s, %s, %s, %s, %s)"""
            cursor.execute(sql, (
                task.title,
                task.description,
                task.due_date,
                task.priority.value,
                task.status.value,
                task.created_at
            ))
            conn.commit()
            cursor.close()
            conn.close()
        except Exception as e:
            print(f"[Error] Adding task to DB failed: {e}")

    # ------------- GET TASK BY ID -------------
    def get_task_by_id(self, task_id: int):
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            sql = "SELECT * FROM tasks WHERE id = %s"
            cursor.execute(sql, (task_id,))
            row = cursor.fetchone()
            conn.close()
            if row:
                return Task(
                    id=row['id'],
                    title=row['title'],
                    description=row['description'],
                    due_date=row['due_date'],
                    priority=Priority(row['priority']),
                    status=Status(row['status']),
                    created_at=row['created_at']
                )
            return None
        except Exception as e:
            print(f"[Error] Getting task by ID failed: {e}")
            return None

    # ------------- UPDATE TASK -------------
    def update_task(self, task: Task):
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            sql = """UPDATE tasks SET title=%s, description=%s, due_date=%s, priority=%s, status=%s 
                     WHERE id=%s"""
            cursor.execute(sql, (
                task.title,
                task.description,
                task.due_date,
                task.priority.value,
                task.status.value,
                task.id
            ))
            conn.commit()
            cursor.close()
            conn.close()
        except Exception as e:
            print(f"[Error] Updating task in DB failed: {e}")

    # ------------- DELETE TASK -------------
    def delete_task(self, task_id: int):
        try:
            conn = get_db_connection()
            cursor = conn.cursor()
            sql = "DELETE FROM tasks WHERE id=%s"
            cursor.execute(sql, (task_id,))
            conn.commit()
            cursor.close()
            conn.close()
        except Exception as e:
            print(f"[Error] Deleting task from DB failed: {e}")
