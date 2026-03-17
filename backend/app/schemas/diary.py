from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class DiaryCreate(BaseModel):
    user_id: int
    content: str
    title: Optional[str] = None


class DiaryUpdate(BaseModel):
    content: Optional[str] = None
    title: Optional[str] = None


class DiaryResponse(BaseModel):
    id: int
    user_id: int
    content: str
    title: Optional[str]
    emotion: Optional[str]
    emotion_score: Optional[float]
    topics: Optional[str]
    tags: Optional[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
