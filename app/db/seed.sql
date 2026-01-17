DROP TABLE IF EXISTS users;
DROP TABLE IF EXISTS orders;

CREATE TABLE users (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    age INTEGER,
    city TEXT
);

CREATE TABLE orders (
    id INTEGER PRIMARY KEY,
    user_id INTEGER,
    amount REAL,
    created_at TEXT,
    FOREIGN KEY (user_id) REFERENCES users(id)
);

INSERT INTO users (id, name, age, city) VALUES
(1, 'Alice', 25, 'Delhi'),
(2, 'Bob', 30, 'Mumbai'),
(3, 'Charlie', 35, 'Bangalore'),
(4, 'Diana', 28, 'Pune');

INSERT INTO orders (id, user_id, amount, created_at) VALUES
(1, 1, 2500.50, '2024-01-01'),
(2, 1, 1500.00, '2024-01-05'),
(3, 2, 3200.75, '2024-01-10'),
(4, 3, 800.00, '2024-01-15'),
(5, 4, 2200.00, '2024-01-20');
