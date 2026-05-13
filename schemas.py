# schemas.py
from pydantic import BaseModel, Field, EmailStr
from typing import Optional
from datetime import datetime

class ProductoBase(BaseModel):
    nombre: str = Field(..., min_length=2, max_length=120)
    precio: float = Field(..., gt=0, description='Precio en CLP')
    stock:  int   = Field(0, ge=0)

class ProductoCreate(ProductoBase):
    pass

class ProductoUpdate(BaseModel):
    nombre: Optional[str]   = None
    precio: Optional[float] = Field(None, gt=0)
    stock:  Optional[int]   = Field(None, ge=0)

class ProductoOut(ProductoBase):
    id: int
    creado_en: datetime

    class Config:
        from_attributes = True