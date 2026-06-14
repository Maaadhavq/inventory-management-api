-- 1. JOINS: Get all products with their category names
SELECT p.name AS product_name, p.sku, p.stock_quantity, c.name AS category_name
FROM products p
JOIN categories c ON p.category_id = c.id;

-- 2. AGGREGATES: Total value of inventory per category
SELECT c.name, SUM(p.price * p.stock_quantity) as total_value
FROM products p
JOIN categories c ON p.category_id = c.id
GROUP BY c.name;

-- 3. TRANSACTIONS: Safely checking out a product
BEGIN;
-- Deduct stock
UPDATE products SET stock_quantity = stock_quantity - 2 WHERE sku = 'ELEC-001';
-- Log the transaction
INSERT INTO inventory_transactions (id, product_id, transaction_type, quantity)
VALUES (gen_random_uuid(), (SELECT id FROM products WHERE sku = 'ELEC-001'), 'OUT', 2);
COMMIT;

-- 4. QUERY OPTIMIZATION: Check how the index is used on SKU lookups
EXPLAIN ANALYZE
SELECT name, price FROM products WHERE sku = 'ELEC-001';
