# Inventory Database ER Diagram

```mermaid
erDiagram
    CATEGORIES {
        varchar id PK
        varchar name UK
        varchar description
    }
    
    PRODUCTS {
        varchar id PK
        varchar sku UK
        varchar name
        float price
        int stock_quantity
        varchar category_id FK
    }
    
    INVENTORY_TRANSACTIONS {
        varchar id PK
        varchar product_id FK
        varchar transaction_type
        int quantity
        timestamp created_at
    }

    CATEGORIES ||--o{ PRODUCTS : "contains"
    PRODUCTS ||--o{ INVENTORY_TRANSACTIONS : "logs"
```
