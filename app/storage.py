from typing import Dict, List, Optional
import threading
from dataclasses import dataclass, field
from datetime import datetime

@dataclass
class TranslationTask:
    """
    In-memory representation of a translation task.
    This replaces the database model.
    """
    id: int
    text: str
    languages: List[str]
    status: str = "in_progress"
    translations: Dict[str, str] = field(default_factory=dict)
    created_at: datetime = field(default_factory=datetime.now)

class InMemoryStorage:
    """
    Simple in-memory storage using dictionaries.
    This replaces all database operations.
    """
    def __init__(self):
        self.tasks: Dict[int, TranslationTask] = {}
        self.next_id = 1
        self.lock = threading.Lock()  # Thread safety for concurrent requests
    
    def create_task(self, text: str, languages: List[str]) -> TranslationTask:
        """Create a new translation task"""
        with self.lock:
            task = TranslationTask(
                id=self.next_id,
                text=text,
                languages=languages
            )
            self.tasks[self.next_id] = task
            self.next_id += 1
            return task
    
    def get_task(self, task_id: int) -> Optional[TranslationTask]:
        """Get a task by ID"""
        return self.tasks.get(task_id)
    
    def update_task(self, task_id: int, translations: Dict[str, str]) -> Optional[TranslationTask]:
        """Update a task with translations"""
        with self.lock:
            if task_id in self.tasks:
                self.tasks[task_id].translations = translations
                self.tasks[task_id].status = "completed"
                return self.tasks[task_id]
            return None
    
    def get_all_tasks(self) -> List[TranslationTask]:
        """Get all tasks (for debugging/admin purposes)"""
        return list(self.tasks.values())

# Global storage instance - acts like our "database"
storage = InMemoryStorage()

def get_storage() -> InMemoryStorage:
    """
    Dependency function that returns the storage instance.
    This replaces get_db() from the database version.
    """
    return storage
