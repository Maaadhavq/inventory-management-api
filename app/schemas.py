from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

class CategoryBase(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    description: Optional[str] = None

class CategoryResponse(CategoryBase):
    id: str
    class Config:
        from_attributes = True

class ProductBase(BaseModel):
    sku: str = Field(..., min_length=3, max_length=50)
    name: str = Field(..., min_length=2, max_length=100)
    price: float = Field(..., gt=0)
    category_id: str

class ProductCreate(ProductBase):
    initial_stock: int = Field(default=0, ge=0)

class ProductResponse(ProductBase):
    id: str
    stock_quantity: int
    category: CategoryResponse
    class Config:
        from_attributes = True

class TransactionCreate(BaseModel):
    transaction_type: str = Field(..., pattern="^(IN|OUT)$")
    quantity: int = Field(..., gt=0)

class TransactionResponse(TransactionCreate):
    id: str
    product_id: str
    created_at: datetime
    class Config:
        from_attributes = True
