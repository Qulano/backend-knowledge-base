import sqlite3

conn = sqlite3.connect(":memory:")
users_test = [("Аня", "Москва"),
              ("Боря", "Питер"),
              ("Ваня", "Москва"),
              ("Галя", "Казань")]

orders_test = [(1, 3000, "paid"),
               (1, 4000, "paid"),
               (1, 10000, "cancelled"),
               (2, 1500, "paid"),
               (3, 2000, "paid"),
               (3, 5000, "cancelled")]

conn.executescript('''
    CREATE TABLE IF NOT EXISTS users (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL,
        city TEXT
    )
''')
conn.executescript('''
    CREATE TABLE IF NOT EXISTS orders (
        id INTEGER PRIMARY KEY,
        user_id INTEGER NOT NULL,
        amount INTEGER,
        status TEXT,
        FOREIGN KEY (user_id) REFERENCES users (id)
    )
''')

conn.executemany('''
    INSERT INTO users (name, city)
    VALUES (?, ?)
''', users_test)
conn.executemany('''
    INSERT INTO orders (user_id, amount, status)
    VALUES (?, ?, ?)
''', orders_test)

print(conn.execute(""" 
    WITH users_stats AS (
    SELECT users.name, users.city, COUNT(orders.id), COALESCE(SUM(orders.amount), 0) AS total_paid, COALESCE(AVG(orders.amount), 0)
    FROM users LEFT JOIN orders ON users.id = orders.user_id
    AND orders.status = 'paid'
    GROUP BY users.name, users.id, users.city )
    SELECT * FROM users_stats
    WHERE total_paid > 1800
    ORDER BY total_paid DESC """).fetchall())
    

print(conn.execute('''SELECT users.name, orders.id FROM users LEFT JOIN orders ON users.id = orders.user_id WHERE orders.id IS NULL''').fetchall())

print(conn.execute('''
                    SELECT users.name, COALESCE(SUM(orders.amount), 0)
                    FROM users LEFT JOIN orders ON users.id = orders.user_id
                    AND orders.status = "paid"
                    GROUP BY users.id''').fetchall())

print(conn.execute(""" 
                    SELECT users.name, COUNT(orders.id), COALESCE(SUM(orders.amount), 0) AS total_paid, COALESCE(AVG(orders.amount), 0)
                    FROM users LEFT JOIN orders ON users.id = orders.user_id
                    AND orders.status = 'paid'
                    GROUP BY users.name, users.id
                    HAVING SUM(orders.amount) > 1800
                    ORDER BY total_paid DESC""").fetchall())

print(f" SQL запрос: {conn.execute(""" WITH users_stats AS (
    SELECT users.name, users.city, COALESCE(SUM(orders.amount), 0) AS total_paid
    FROM users LEFT JOIN orders ON users.id = orders.user_id
    AND orders.status = 'paid'
    GROUP BY users.name, users.id, users.city )
    SELECT name, city, total_paid,
    ROW_NUMBER() OVER(PARTITION BY city ORDER BY total_paid DESC) AS city_rank,
    SUM(total_paid) OVER(PARTITION BY city) AS city_total 
    FROM users_stats""").fetchall()} ")

print(conn.execute("""
    SELECT id, user_id, amount,
    ROW_NUMBER() OVER(ORDER BY amount DESC) AS rn,
    DENSE_RANK() OVER(ORDER BY amount DESC) AS dense_rank,
    RANK() OVER(ORDER BY amount DESC) AS rnk
    FROM orders""").fetchall())

print(conn.execute("""
    SELECT id, user_id, amount,
    LAG(amount) OVER(PARTITION BY user_id ORDER BY id),
    SUM(amount) OVER(PARTITION BY user_id ORDER BY id)
    FROM orders WHERE status = 'paid' """).fetchall())
    
print(conn.execute("""
    WITH ranked_orders AS (
        SELECT id, ROW_NUMBER() OVER(PARTITION BY user_id ORDER BY amount DESC) AS rn, amount FROM orders WHERE status = 'paid' )
    SELECT id, amount FROM ranked_orders WHERE rn = 1 """).fetchall())
    
print(conn.execute("""
    EXPLAIN QUERY PLAN SELECT * FROM orders WHERE user_id = 1""").fetchall())
    
conn.execute("""
    CREATE INDEX idx_orders_user_id ON orders(user_id)""")
    
print(conn.execute("""
    EXPLAIN QUERY PLAN SELECT * FROM orders WHERE user_id = 1""").fetchall())
    
print(conn.execute("""
    SELECT COUNT(DISTINCT user_id), SUM(CASE WHEN status = 'paid' THEN amount ELSE 0 END), SUM(CASE WHEN status = 'cancelled' THEN amount ELSE 0 END) FROM orders""").fetchall())




