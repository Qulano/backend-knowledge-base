import sqlite3
clients = [
    (1, "Alice", 1000),
    (2, "Bob", 500)
]

conn = sqlite3.connect(":memory:")
conn.executescript('''
    CREATE TABLE IF NOT EXISTS accounts (
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE,
        balance INTEGER CHECK(balance>=0)
    )
''')
conn.executemany('''
    INSERT INTO accounts (id, name, balance)
    VALUES (?, ?, ?)
''', clients)

conn.commit()

def transaction(name_sender, name_receiver, amount, conn, fail_midway=False,):
    try:
        query_for_sender = '''
            UPDATE accounts
            SET balance = balance - ?
            WHERE name = ?
        '''
        conn.execute(query_for_sender, (amount, name_sender))
        if fail_midway:
            raise RuntimeError("Ошибка, откат транзакции")
        
        query_for_receiver = '''
            UPDATE accounts
            SET balance = balance + ?
            WHERE NAME = ?
        '''
        conn.execute(query_for_receiver, (amount, name_receiver))
        
        conn.commit()
        print("Успех")
    except Exception as e:
        print(e)
        conn.rollback()
        
transaction("Alice", "Bob", 300, conn)

print(conn.execute('''
    SELECT balance FROM accounts''').fetchall())

transaction("Alice", "Bob", 300, conn, fail_midway=True)

print(conn.execute('''
    SELECT balance FROM accounts''').fetchall())

transaction("Alice", "Bob", 5000, conn)
print(conn.execute('''
    SELECT balance FROM accounts''').fetchall())



    

