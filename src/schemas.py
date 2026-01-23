from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class TermBase(BaseModel):
    """Базовая схема термина"""
    term: str = Field(..., min_length=1, max_length=100, description="Название термина")
    description: str = Field(..., min_length=1, description="Описание термина")
    category: str = Field("Общий", max_length=50, description="Категория термина")

class TermCreate(BaseModel):
    """Схема для создания термина"""
    term: str = Field(..., min_length=1, max_length=100, description="Название термина")
    description: str = Field(..., min_length=1, description="Описание термина")
    category: Optional[str] = Field("Общий", max_length=50, description="Категория термина")

class TermUpdate(BaseModel):
    """Схема для обновления термина"""
    term: Optional[str] = Field(None, min_length=1, max_length=100)
    description: Optional[str] = Field(None, min_length=1)
    category: Optional[str] = Field(None, max_length=50)

class TermResponse(BaseModel):
    """Схема ответа с термином"""
    id: int
    term: str
    description: str
    category: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True
        