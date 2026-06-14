from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import text
from typing import List
from contextlib import asynccontextmanager

from . import models, schemas
from .database import engine, get_db, Base

@asynccontextmanager
async def lifespan(app: FastAPI):
    Base.metadata.create_all(bind=engine)
    yield

app = FastAPI(title="Inventory Management API", lifespan=lifespan)

@app.post("/categories", response_model=schemas.CategoryResponse, status_code=status.HTTP_201_CREATED)
def create_category(category: schemas.CategoryBase, db: Session = Depends(get_db)):
    db_cat = models.Category(**category.model_dump())
    db.add(db_cat)
    try:
        db.commit()
        db.refresh(db_cat)
    except Exception:
        db.rollback()
        raise HTTPException(status_code=409, detail="Category name already exists")
    return db_cat

@app.get("/categories", response_model=List[schemas.CategoryResponse])
def get_categories(db: Session = Depends(get_db)):
    return db.query(models.Category).all()

@app.post("/products", response_model=schemas.ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(product: schemas.ProductCreate, db: Session = Depends(get_db)):
    cat = db.query(models.Category).filter(models.Category.id == product.category_id).first()
    if not cat:
        raise HTTPException(status_code=404, detail="Category not found")
        
    db_prod = models.Product(
        sku=product.sku,
        name=product.name,
        price=product.price,
        stock_quantity=product.initial_stock,
        category_id=product.category_id
    )
    db.add(db_prod)
    
    try:
        db.commit()
        db.refresh(db_prod)
        
        if product.initial_stock > 0:
            tx = models.InventoryTransaction(
                product_id=db_prod.id,
                transaction_type='IN',
                quantity=product.initial_stock
            )
            db.add(tx)
            db.commit()
            
    except Exception:
        db.rollback()
        raise HTTPException(status_code=409, detail="SKU already exists")
        
    return db_prod

@app.get("/products", response_model=List[schemas.ProductResponse])
def get_products(db: Session = Depends(get_db)):
    return db.query(models.Product).all()

@app.post("/products/{product_id}/transactions", response_model=schemas.TransactionResponse, status_code=status.HTTP_201_CREATED)
def log_transaction(product_id: str, tx: schemas.TransactionCreate, db: Session = Depends(get_db)):
    prod = db.query(models.Product).filter(models.Product.id == product_id).first()
    if not prod:
        raise HTTPException(status_code=404, detail="Product not found")
        
    if tx.transaction_type == 'OUT' and prod.stock_quantity < tx.quantity:
        raise HTTPException(status_code=400, detail="Not enough stock")
        
    if tx.transaction_type == 'IN':
        prod.stock_quantity += tx.quantity
    else:
        prod.stock_quantity -= tx.quantity
        
    db_tx = models.InventoryTransaction(
        product_id=product_id,
        transaction_type=tx.transaction_type,
        quantity=tx.quantity
    )
    db.add(db_tx)
    db.commit()
    db.refresh(db_tx)
    
    return db_tx
