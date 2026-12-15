-- Start fresh each time this file runs
DROP TABLE IF EXISTS order_items, orders, products, customers;

-- 1. Tables
CREATE TABLE customers (
    customer_id SERIAL PRIMARY KEY,
    name        TEXT NOT NULL,
    city        TEXT NOT NULL,
    joined_on   DATE NOT NULL
);

CREATE TABLE products (
    product_id SERIAL PRIMARY KEY,
    name       TEXT NOT NULL,
    category   TEXT NOT NULL,
    price      NUMERIC(10, 2) NOT NULL
);

CREATE TABLE orders (
    order_id    SERIAL PRIMARY KEY,
    customer_id INT NOT NULL REFERENCES customers (customer_id),
    order_date  DATE NOT NULL
);

CREATE TABLE order_items (
    order_id   INT NOT NULL REFERENCES orders (order_id),
    product_id INT NOT NULL REFERENCES products (product_id),
    quantity   INT NOT NULL CHECK (quantity > 0),
    PRIMARY KEY (order_id, product_id)
);

-- 2. Data
INSERT INTO customers (name, city, joined_on) VALUES
    ('Asha',   'Bengaluru', '2026-01-05'),
    ('Ravi',   'Mumbai',    '2026-01-18'),
    ('Meera',  'Chennai',   '2026-02-02'),
    ('Karan',  'Delhi',     '2026-02-20'),
    ('Neha',   'Bengaluru', '2026-03-11'),
    ('Vikram', 'Pune',      '2026-04-01');

INSERT INTO products (name, category, price) VALUES
    ('Linen shirt',     'Tops',        1499),
    ('Graphic tee',     'Tops',         799),
    ('Summer dress',    'Dresses',     2499),
    ('Maxi dress',      'Dresses',     3199),
    ('Running shoes',   'Shoes',       4599),
    ('Canvas sneakers', 'Shoes',       2299),
    ('Denim jacket',    'Outerwear',   3999),
    ('Wool scarf',      'Accessories',  999);

INSERT INTO orders (customer_id, order_date) VALUES
    (1, '2026-01-10'),
    (2, '2026-01-25'),
    (1, '2026-02-14'),
    (3, '2026-02-15'),
    (4, '2026-03-03'),
    (5, '2026-03-20'),
    (2, '2026-04-05'),
    (3, '2026-04-22'),
    (1, '2026-05-09'),
    (4, '2026-05-30');

INSERT INTO order_items (order_id, product_id, quantity) VALUES
    (1, 1, 2), (1, 5, 1),
    (2, 3, 1),
    (3, 4, 1), (3, 6, 1),
    (4, 2, 3),
    (5, 5, 1), (5, 7, 1),
    (6, 3, 2), (6, 2, 1),
    (7, 1, 1), (7, 6, 1),
    (8, 4, 1),
    (9, 7, 1), (9, 2, 2),
    (10, 5, 2);