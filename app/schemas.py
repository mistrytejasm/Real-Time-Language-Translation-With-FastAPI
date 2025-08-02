from pydantic import BaseModel
from typing import List, Dict, Optional

class TranslationRequest(BaseModel):
    """Schema for incoming translation requests"""
    text: str
    languages: List[str]

class TaskResponse(BaseModel):
    """Schema for task creation response"""
    task_id: int

class TranslationStatus(BaseModel):
    """Schema for checking translation status"""
    task_id: int
    status: str
    translations: Optional[Dict[str, str]] = None
