-- Seed Data

INSERT INTO categories (id, name, description) VALUES
('cat-1', 'Electronics', 'Gadgets, devices, and accessories'),
('cat-2', 'Office Supplies', 'Pens, paper, and desk organizers');

INSERT INTO products (id, sku, name, price, stock_quantity, category_id) VALUES
('prod-1', 'ELEC-001', 'Wireless Mouse', 25.99, 100, 'cat-1'),
('prod-2', 'ELEC-002', 'Mechanical Keyboard', 120.00, 50, 'cat-1'),
('prod-3', 'OFF-001', 'Notebook', 4.50, 500, 'cat-2');

INSERT INTO inventory_transactions (id, product_id, transaction_type, quantity) VALUES
('tx-1', 'prod-1', 'IN', 100),
('tx-2', 'prod-2', 'IN', 50),
('tx-3', 'prod-3', 'IN', 500);
