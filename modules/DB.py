import sqlite3

DB_NAME = 'iphone.db'


def connect_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS users (
        name TEXT NOT NULL,
        link TEXT UNIQUE,
        price TEXT,
        status TEXT,
        sale TEXT,
        locate TEXT,
        date TEXT,
        photo TEXT,
        owner TEXT,
        info TEXT
    )
    ''')
    return conn, cursor


def close_db(conn):
    conn.commit()
    conn.close()


def get_all_links() -> list[str]:
    conn, cursor = connect_db()
    cursor.execute('SELECT link FROM users')
    rows = cursor.fetchall()
    close_db(conn)
    return [row[0] for row in rows if row[0]]


def delete_record(link: str):
    conn, cursor = connect_db()
    cursor.execute('DELETE FROM users WHERE link = ?', (link,))
    close_db(conn)


def get_all_data() -> list[tuple]:
    conn, cursor = connect_db()
    cursor.execute('SELECT * FROM users ORDER BY date')
    data = cursor.fetchall()
    close_db(conn)
    return data


def add_to_db(info: list):
    conn, cursor = connect_db()
    cursor.execute('''
        INSERT OR IGNORE INTO users (name, link, price, status, sale, locate, date, photo, owner, info)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', info)
    close_db(conn)