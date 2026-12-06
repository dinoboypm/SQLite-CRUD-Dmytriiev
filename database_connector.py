import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_NAME = os.path.join(BASE_DIR, 'database.db')


def create_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def create_db_table():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS books (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            author TEXT NOT NULL,
            year INTEGER NOT NULL,
            status TEXT NOT NULL DEFAULT 'available'
        )
    ''')
    conn.commit()
    conn.close()


# C (Create)
def insert_item(data):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "INSERT INTO books (title, author, year, status) VALUES (?, ?, ?, ?)",
        (data['title'], data['author'], data['year'], data['status'])
    )
    conn.commit()
    conn.close()


# R (Read All)
def get_all_items():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books ORDER BY id DESC")
    items = cursor.fetchall()
    conn.close()
    return items


# R (Read One)
def get_item_by_id(item_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM books WHERE id = ?", (item_id,))
    item = cursor.fetchone()
    conn.close()
    return item


# U (Update)
def update_item(item_id, new_data):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute(
        "UPDATE books SET title = ?, author = ?, year = ?, status = ? WHERE id = ?",
        (new_data['title'], new_data['author'], new_data['year'], new_data['status'], item_id)
    )
    conn.commit()
    conn.close()


# D (Delete)
def delete_item(item_id):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM books WHERE id = ?", (item_id,))
    conn.commit()
    conn.close()