from dataclasses import dataclass
from datetime import datetime
from enum import Enum

class Priority(Enum):
    LOW = 'low'
    MEDIUM = 'medium'
    HIGH = 'high'

class Status(Enum):
    PENDING = 'pending'
    IN_PROGRESS = 'in_progress'
    COMPLETED = 'completed'

class Task:
    def __init__(self, id: int,
                 title: str,
                 description: str,
                 due_date: datetime,
                 priority: Priority,
                 status: Status, 
                 created_at: datetime):
        
        self.id = id
        self.title = title
        self.description = description
        self.due_date = due_date
        self.priority = priority
        self.status = status
        self.created_at = created_at