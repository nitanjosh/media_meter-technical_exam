Task Manager Application
========================

Description:
-------------
This is a command-line Task Manager application written in Python. 
It allows users to manage tasks with the ability to:

1. List all tasks with optional filtering and sorting.
2. Add new tasks with title, description, due date, priority, and status.
3. Update existing tasks while keeping previous values if desired.
4. Delete tasks by ID.
5. Mark tasks as completed.
6. Exit the program.

The application uses a MySQL database to store tasks and their details.

---

Requirements:
-------------
1. Python 3.x
2. MySQL Server
3. Python Packages:
   - mysql-connector-python
   - (Optional) cryptography if using sha256_password authentication

Install required packages with:

    python3 -m pip install mysql-connector-python cryptography

---

Database Setup:
---------------
1. Open MySQL terminal:

    mysql -u root -p

2. Create database:

    CREATE DATABASE task_manager;

3. Use the database:

    USE task_manager;

4. Create `tasks` table:

    CREATE TABLE tasks (
        id INT AUTO_INCREMENT PRIMARY KEY,
        title VARCHAR(255) NOT NULL,
        description TEXT,
        due_date DATE,
        priority ENUM('low','medium','high') NOT NULL,
        status ENUM('pending','in_progress','completed') NOT NULL,
        created_at DATETIME NOT NULL
    );

---

Project Files:
---------------
1. `main.py`         - Main command-line interface for user interaction.
2. `models.py`       - Task, Priority, and Status classes.
3. `repository.py`   - Handles database operations (CRUD).
4. `service.py`      - TaskManager service: business logic for tasks.
5. `db.py`           - Database connection helper.

---

How to Run:
------------
1. Open terminal and navigate to project folder:

    cd /path/to/project/folder

2. Run the program:

    python3 main.py

3. Follow the on-screen menu:
   - Select options 1-6 for listing, adding, updating, deleting, marking tasks, or exiting.
   - Follow prompts for input (leave blank to skip optional fields).

Author:
--------
Nethan Josh Bisares

Date:
------
January 2026

