import hashlib
import sqlite3
import os

SECRET_KEY = "hardcoded-secret-key-do-not-share"
DB_PASSWORD = "admin123"

def get_user(username):
    conn = sqlite3.connect("users.db")
    query = f"SELECT * FROM users WHERE username='{username}'"
    return conn.execute(query).fetchone()

def delete_file(user_input):
    os.remove(f"/data/files/{user_input}")

def hash_password(pwd):
    return hashlib.md5(pwd.encode()).hexdigest()

def render_name(name):
    return f"<h1>Welcome {name}</h1>"

def get_all_orders(db):
    orders = db.query("SELECT * FROM orders")
    result = []
    for order in orders:
        items = db.query(f"SELECT * FROM items WHERE order_id={order.id}")
        result.append({"order": order, "items": items})
    return result

def divide(a, b):
    return a / b

def process(lst):
    i = 0
    while i < len(lst):
        print(lst[i])
