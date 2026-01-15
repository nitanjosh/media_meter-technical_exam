from repository import TaskRepository
from service import TaskManager
from models import Task, Priority, Status
from datetime import datetime

#User Input Priority
def input_priority(default=None):
    while True:
        print("Select Priority: 1) LOW 2) MEDIUM 3) HIGH")
        choice = input("Priority Number: ").strip()
        if choice == '1':
            return Priority.LOW
        elif choice == '2':
            return Priority.MEDIUM
        elif choice == '3':
            return Priority.HIGH
        elif default:
            return default
        else:
            print("Invalid input. Please enter 1, 2, or 3.")

#User Input Status
def input_status(default=None):
    while True:
        print("Select Status: 1) PENDING 2) IN_PROGRESS 3) COMPLETED")
        choice = input("Status Number: ").strip()
        if choice == '1':
            return Status.PENDING
        elif choice == '2':
            return Status.IN_PROGRESS
        elif choice == '3':
            return Status.COMPLETED
        elif default:
            return default
        else:
            print("Invalid input. Please enter 1, 2, or 3.")

def parse_date(date_str):
    if not date_str.strip():
        return None
    try:
        return datetime.strptime(date_str.strip(), "%Y-%m-%d")
    except ValueError:
        print("Invalid date format. Use YYYY-MM-DD. Ignoring date.")
        return None

#MAIN
def main():
    repo = TaskRepository()
    manager = TaskManager(repo)

    while True:
        print("\n--- Task Manager ---")
        print("1. List Tasks")
        print("2. Add Task")
        print("3. Update Task")
        print("4. Delete Task")
        print("5. Mark Task as Completed")
        print("6. Exit")

        choice = input("Select an option: ").strip()

        #List Tasks
        if choice == '1':
            try:
                #Ask user if want to filter/sort
                action = input("Do you want to (f)ilter, (s)ort, or press Enter to list all tasks? ").strip().lower()

                title_filter = None
                status_filter = None
                priority_filter = None
                sort_by = 'created_at'
                descending = False

                #Filter and Sort Tasks
                if action == 'f':
                    title_filter = input("Filter by Title (leave blank for no filter): ").strip() or None

                    print("Filter by Status (leave blank for all): ")
                    status_filter = input_status(default=None)

                    print("Filter by Priority (leave blank for all): ")
                    priority_filter = input_priority(default=None)

                    # Ask if they want to sort after filtering
                    do_sort = input("Do you want to sort the filtered tasks? (y/n): ").strip().lower()
                    if do_sort == 'y':
                        print("Sort by options: 1) created_at 2) due_date 3) priority 4) title")
                        sort_choice = input("Select sort option number: ").strip()
                        sort_map = {'1': 'created_at', '2': 'due_date', '3': 'priority', '4': 'title'}
                        sort_by = sort_map.get(sort_choice, 'created_at')

                        descending = input("Sort descending? (y/n): ").strip().lower() == 'y'

                #Sort Task
                elif action == 's':
                    print("Sort by options: 1) created_at 2) due_date 3) priority 4) title")
                    sort_choice = input("Select sort option number: ").strip()
                    sort_map = {'1': 'created_at', '2': 'due_date', '3': 'priority', '4': 'title'}
                    sort_by = sort_map.get(sort_choice, 'created_at')

                    descending = input("Sort descending? (y/n): ").strip().lower() == 'y'

                #List Tasks
                tasks = manager.list_tasks(
                    title=title_filter,
                    status=status_filter,
                    priority=priority_filter,
                    sort_by=sort_by,
                    descending=descending
                )

                if tasks:
                    print("\n--- Tasks ---")
                    for t in tasks:
                        due = t.due_date.strftime("%Y-%m-%d") if t.due_date else "N/A"
                        print(f"ID: {t.id} | Title: {t.title} | Priority: {t.priority.value} "
                            f"| Status: {t.status.value} | Due Date: {due} | Created At: {t.created_at}")
                else:
                    print("No tasks found.")

            except Exception as e:
                print(f"[Error] Listing tasks failed: {e}")


        #Add Task
        elif choice == '2':
            try:
                title = input("Title: ").strip()
                description = input("Description: ").strip()
                due_date = parse_date(input("Due Date (YYYY-MM-DD) or leave blank: "))
                priority = input_priority()
                status = Status.PENDING
                created_at = datetime.now()

                task = Task(
                    id=None,
                    title=title,
                    description=description,
                    due_date=due_date,
                    priority=priority,
                    status=status,
                    created_at=created_at
                )
                manager.add_task(task)
            except Exception as e:
                print(f"[Error] Adding task failed: {e}")

        #Update Task
        elif choice == '3':
            try:
                task_id = int(input("Enter Task ID to update: "))

                # Fetch existing task
                existing_task = manager.repo.get_task_by_id(task_id)
                if not existing_task:
                    print(f"No task found with ID {task_id}")
                    continue

                title = input(f"New Title (leave blank to keep '{existing_task.title}'): ").strip()
                description = input(f"New Description (leave blank to keep current): ").strip()
                due_date = parse_date(input(f"New Due Date (YYYY-MM-DD) or leave blank to keep current: "))
                priority = input_priority(default=existing_task.priority)
                status = input_status(default=existing_task.status)
                created_at = existing_task.created_at  # keep original

                task = Task(
                    id=task_id,
                    title=title if title else existing_task.title,
                    description=description if description else existing_task.description,
                    due_date=due_date if due_date else existing_task.due_date,
                    priority=priority,
                    status=status,
                    created_at=created_at
                )
                manager.update_task(task)
            except ValueError:
                print("Invalid input! Task ID must be a number.")
            except Exception as e:
                print(f"[Error] Updating task failed: {e}")

        #Deletes Task
        elif choice == '4':
            try:
                task_id = int(input("Enter Task ID to delete: "))
                manager.delete_task(task_id)
            except ValueError:
                print("Invalid input! Task ID must be a number.")
            except Exception as e:
                print(f"[Error] Deleting task failed: {e}")

        #Mark the Tasks "Complete"
        elif choice == '5':
            try:
                task_id = int(input("Enter Task ID to mark as completed: "))
                manager.task_completed(task_id)
            except ValueError:
                print("Invalid input! Task ID must be a number.")
            except Exception as e:
                print(f"[Error] Marking task as completed failed: {e}")

        #Exit Program
        elif choice == '6':
            print("Exiting Task Manager...")
            break

        else:
            print("Invalid option! Please select 1-6.")

if __name__ == "__main__":
    main()
