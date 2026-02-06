import sqlite3

conn=sqlite3.connect('SalesDB/sales.db')
cursor=conn.cursor()

cursor.execute('''
               CREATE TABLE IF NOT EXISTS sales(
                   id INTEGER PRIMARY KEY AUTOINCREMENT,
                   customer_name TEXT NOT NULL,
                   product_name TEXT NOT NULL,
                   quantity INTEGER NOT NULL,
                   price REAL NOT NULL,
                   sale_date TEXT NOT NULL
                   )
                ''')

cursor.execute('''
               INSERT INTO sales (customer_name, product_name, quantity, price, sale_date)
               VALUES('Alice', 'Laptop', 1, 999.99, '2024-06-01'),
                     ('Bob', 'Smartphone', 2, 499.99, '2024-06-02'),
                     ('Charlie', 'Headphones', 3, 199.99, '2024-06-03'),
                     ('David','Monitor', 1, 299.99, '2024-06-04'),
                     ('Eve', 'Keyboard', 2, 89.99, '2024-06-05'),
                     ('Frank', 'Mouse', 1, 49.99, '2024-06-06'),
                     ('Grace','printer', 1, 149.99, '2024-06-07'),
                     ('Heidi', 'Webcam', 2, 79.99, '2024-06-08'),
                     ('Ivan', 'External Hard Drive', 1, 129.99, '2024-06-09'),
                     ('Judy', 'USB Flash Drive', 3, 19.99, '2024-06-10')
                ''')
conn.commit()