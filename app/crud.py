from sqlalchemy.orm import Session
from . import models, schemas
from typing import List, Dict

def create_translation_task(db: Session, text: str, languages: List[str]):
    """
    Creates a new translation task in the database.
    
    Args:
        db: Database session
        text: Text to be translated
        languages: List of target languages
    
    Returns:
        The created translation task with its ID
    """
    # Create new translation task object
    db_task = models.TranslationTask(
        text=text,
        languages=languages,
        status="in_progress"
    )
    
    # Add to database session
    db.add(db_task)
    # Save changes to database
    db.commit()
    # Refresh to get the auto-generated ID
    db.refresh(db_task)
    
    return db_task

def get_translation_task(db: Session, task_id: int):
    """
    Retrieves a translation task by its ID.
    
    Args:
        db: Database session
        task_id: ID of the task to retrieve
    
    Returns:
        The translation task or None if not found
    """
    return db.query(models.TranslationTask).filter(
        models.TranslationTask.id == task_id
    ).first()

def update_translation_task(db: Session, task_id: int, translations: Dict[str, str]):
    """
    Updates a translation task with completed translations.
    
    Args:
        db: Database session
        task_id: ID of the task to update
        translations: Dictionary of completed translations
    """
    # Find the task
    task = db.query(models.TranslationTask).filter(
        models.TranslationTask.id == task_id
    ).first()
    
    if task:
        # Update with translations and mark as completed
        task.translations = translations
        task.status = "completed"
        # Save changes
        db.commit()
        db.refresh(task)
    
    return task
