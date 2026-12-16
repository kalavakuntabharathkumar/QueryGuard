INSERT INTO customers (name, region) VALUES
('Asha Rao', 'South'), ('Ravi Menon', 'South'), ('Neha Shah', 'West'),
('Arjun Das', 'East'), ('Mira Kapoor', 'North'), ('Dev Iyer', 'West');

INSERT INTO orders (customer_id, order_date, status) VALUES
(1, '2026-12-02', 'paid'), (1, '2026-12-10', 'paid'),
(2, '2026-12-12', 'pending'), (3, '2026-12-15', 'paid'),
(4, '2026-12-17', 'cancelled'), (5, '2026-12-19', 'paid'),
(6, '2026-12-20', 'paid'), (2, '2026-12-21', 'paid');

INSERT INTO order_items (order_id, product_name, category, quantity, unit_price) VALUES
(1, 'Desk Lamp', 'Home', 2, 850), (1, 'Notebook', 'Stationery', 5, 80),
(2, 'Keyboard', 'Electronics', 1, 2200), (3, 'Pen Set', 'Stationery', 3, 150),
(4, 'Headphones', 'Electronics', 2, 1800), (5, 'Chair', 'Home', 1, 4500),
(6, 'Monitor', 'Electronics', 1, 12000), (7, 'Desk Lamp', 'Home', 3, 850),
(8, 'Notebook', 'Stationery', 8, 80);
