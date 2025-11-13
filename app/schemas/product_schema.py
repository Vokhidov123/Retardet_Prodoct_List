from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class ProductCreate(BaseModel):
    name: str = Field(..., min_length=1)

class ReadName(BaseModel):
    name: str

class ReadId(BaseModel):
    id: int

# Основная схема для продукта
class ProductResponse(BaseModel):
    id: int
    name: str
    created_at: datetime

    class Config:
        from_attributes = True  # Используй from_attributes вместо orm_mode для Pydantic v2

# Схема для ответа API с одним продуктом
class ProductApiResponse(BaseModel):
    status_code: int
    message: str
    data: Optional[ProductResponse] = None

# Схема для ответа API со списком продуктов
class ProductListApiResponse(BaseModel):
    status_code: int
    message: str
    data: List[ProductResponse] = []