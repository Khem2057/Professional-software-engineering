import sqlite3

# create table if don't exist
# conn = sqlite3.connect('example.db')
# cursor = conn.cursor()
# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS users (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         name TEXT NOT NULL,
#         age INTEGER NOT NULL
#     )
# """)
# conn.commit()
# conn.close()




# conn = sqlite3.connect('example.db')
# cursor = conn.cursor()
# cursor.execute("""
#     CREATE TABLE IF NOT EXISTS orders (
#         id INTEGER PRIMARY KEY AUTOINCREMENT,
#         user_id Integer NOT NULL References users(id),
#         total_cents INTEGER NOT NULL
#     )
# """)
# conn.commit()
# conn.close()




# conn = sqlite3.connect('example.db')
# cursor = conn.cursor()
# cursor.execute(" ALTER TABLE users ADD COLUMN email TEXT")
# conn.commit()
# conn.close()




# name and age 
# users = [
#     ("Khem", "25"),
#     ("John", "23"),
#     ("Alice", "20"),
#     ("Bob", "30"),
# ]
# conn = sqlite3.connect('example.db')
# cursor = conn.cursor()
# cursor.executemany("""
#     Insert INTO users (name, age) VALUES (?, ?)
# """, users)

# cursor.execute("SELECT name, age FROM users ORDER BY id")
# for row in cursor.fetchall():
#     print(row)

# conn.commit()
# conn.close()




orders = [
    (1, 100),
    (2, 200),
    (3, 150),
    (4, 300),
]
conn = sqlite3.connect('example.db')
cursor = conn.cursor()
cursor.executemany("""
    Insert INTO orders (user_id, total_cents) VALUES (?, ?)
""", orders)

cursor.execute("SELECT user_id, total_cents FROM orders ORDER BY id")
for row in cursor.fetchall():
    print(row)

conn.commit()
conn.close()



# select by name 
# conn = sqlite3.connect('example.db')
# cursor = conn.cursor()
# command = "SELECT * FROM users WHERE name = ?"
# cursor.execute(command, ("Khem",))
# print(cursor.fetchall())
# conn.commit()
# conn.close()



# select all order by name
# conn = sqlite3.connect('example.db')
# cursor = conn.cursor()
# command = "SELECT * FROM users ORDER BY name"
# cursor.execute(command)
# print(cursor.fetchall())
# conn.commit()
# conn.close()    


# drop table 
# conn = sqlite3.connect('example.db')
# cursor = conn.cursor()
# cursor.execute("DROP TABLE IF EXISTS users")
# conn.commit()
# conn.close()