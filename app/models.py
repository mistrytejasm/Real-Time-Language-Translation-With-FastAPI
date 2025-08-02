from sqlalchemy import Column, Integer, String, Text, JSON
from .storage import Base

class TranslationTask(Base):
    """
    Database model for storing translation tasks.
    This creates a table called 'translation_tasks' in your database.
    """
    __tablename__ = "translation_tasks"
    
    # Primary key - unique identifier for each translation
    id = Column(Integer, primary_key=True, index=True)
    
    # The original text to be translated
    text = Column(Text, nullable=False)
    
    # List of target languages (stored as JSON)
    languages = Column(JSON, nullable=False)
    
    # Current status of the translation (in_progress, completed, failed)
    status = Column(String, default="in_progress")
    
    # The actual translations (stored as JSON: {"spanish": "hola", "french": "bonjour"})
    translations = Column(JSON, default={})
