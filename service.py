from datetime import datetime
from models import Priority, Task, Status

class TaskManager:
    def __init__(self, repo):
        self.repo = repo

    # ================= LIST TASKS =================
    def list_tasks(self,
                   title: str = None,
                   status: Status = None,
                   priority: Priority = None,
                   due_date: datetime = None,
                   created_at: datetime = None,
                   sort_by: str = "created_at",
                   descending: bool = False):
        try:
            tasks = self.repo.list()
            tasks = self.filter_tasks(tasks, title, status, priority, due_date, created_at)
            tasks = self.sort_tasks(tasks, sort_by, descending)
            return tasks
        except Exception as e:
            print(f"[Error] Listing tasks failed: {e}")
            return []

    # ================= ADD TASK =================
    def add_task(self, task: Task):
        try:
            if not task.title or not task.title.strip():
                raise ValueError("Task title cannot be empty.")
            if not isinstance(task.priority, Priority):
                raise ValueError("Invalid priority value.")
            if not isinstance(task.status, Status):
                raise ValueError("Invalid status value.")
            if not isinstance(task.due_date, datetime):
                raise ValueError("Due date must be a datetime object.")

            self.repo.add_task(task)
            print(f"[Success] Task '{task.title}' added successfully.")
        except Exception as e:
            print(f"[Error] Adding task failed: {e}")

    # ================= FILTER TASKS =================
    def filter_tasks(self, tasks, title=None, status=None, priority=None, due_date=None, created_at=None):
        try:
            filtered_tasks = []
            for task in tasks:
                if title and title.lower() not in task.title.lower():
                    continue
                if status and task.status != status:
                    continue
                if priority and task.priority != priority:
                    continue
                if due_date and task.due_date != due_date:
                    continue
                if created_at and task.created_at != created_at:
                    continue
                filtered_tasks.append(task)
            return filtered_tasks
        except Exception as e:
            print(f"[Error] Filtering tasks failed: {e}")
            return []

    # ================= SORT TASKS =================
    def sort_tasks(self, tasks, sort_by="created_at", descending=False):
        try:
            if sort_by == 'priority':
                priority_rank = {Priority.HIGH: 0, Priority.MEDIUM: 1, Priority.LOW: 2}
                return sorted(tasks, key=lambda x: priority_rank[x.priority], reverse=descending)
            elif sort_by == 'created_at':
                return sorted(tasks, key=lambda x: x.created_at, reverse=descending)
            elif sort_by == 'due_date':
                return sorted(tasks, key=lambda x: x.due_date, reverse=descending)
            elif sort_by == 'title':
                return sorted(tasks, key=lambda x: x.title.lower(), reverse=descending)
            return tasks
        except Exception as e:
            print(f"[Error] Sorting tasks failed: {e}")
            return tasks

    # ================= MARK TASK COMPLETED =================
    def task_completed(self, task_id: int):
        try:
            if not isinstance(task_id, int) or task_id <= 0:
                raise ValueError("Invalid task ID.")

            task = self.repo.get_task_by_id(task_id)
            if task:
                task.status = Status.COMPLETED
                self.repo.update_task(task)
                print(f"[Success] Task '{task.title}' marked as completed.")
            else:
                print(f"[Warning] No task found with ID {task_id}.")
        except Exception as e:
            print(f"[Error] Marking task completed failed: {e}")

    # ================= UPDATE TASK =================
    def update_task(self, task: Task):
        try:
            if not task.id:
                raise ValueError("Task ID is required for update.")
            if not task.title or not task.title.strip():
                raise ValueError("Task title cannot be empty.")

            self.repo.update_task(task)
            print(f"[Success] Task '{task.title}' updated successfully.")
        except Exception as e:
            print(f"[Error] Updating task failed: {e}")

    # ================= DELETE TASK =================
    def delete_task(self, task_id: int):
        try:
            if not isinstance(task_id, int) or task_id <= 0:
                raise ValueError("Invalid task ID.")

            self.repo.delete_task(task_id)
            print(f"[Success] Task with ID {task_id} deleted successfully.")
        except Exception as e:
            print(f"[Error] Deleting task failed: {e}")
