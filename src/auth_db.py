import sqlite3
from contextlib import closing
import hashlib

DB_PATH = 'user_sessions.db'

def init_db():
    with closing(sqlite3.connect(DB_PATH)) as conn:
        with conn:
            conn.execute('''
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL
                )
            ''')
            conn.execute('''
                CREATE TABLE IF NOT EXISTS sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    session_token TEXT NOT NULL,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY(user_id) REFERENCES users(id)
                )
            ''')

def hash_password(password: str) -> str:
    return hashlib.sha256(password.encode('utf-8')).hexdigest()

def register_user(username: str, password: str) -> bool:
    try:
        with closing(sqlite3.connect(DB_PATH)) as conn:
            with conn:
                conn.execute(
                    'INSERT INTO users (username, password_hash) VALUES (?, ?)',
                    (username, hash_password(password))
                )
        return True
    except sqlite3.IntegrityError:
        return False

def authenticate_user(username: str, password: str) -> int:
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.execute(
            'SELECT id, password_hash FROM users WHERE username = ?', (username,)
        )
        row = cur.fetchone()
        if row and row[1] == hash_password(password):
            return row[0]  # user_id
    return None

def create_session(user_id: int, session_token: str):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        with conn:
            conn.execute(
                'INSERT INTO sessions (user_id, session_token) VALUES (?, ?)',
                (user_id, session_token)
            )

def get_user_by_session(session_token: str):
    with closing(sqlite3.connect(DB_PATH)) as conn:
        cur = conn.execute(
            'SELECT users.id, users.username FROM users JOIN sessions ON users.id = sessions.user_id WHERE sessions.session_token = ?',
            (session_token,)
        )
        return cur.fetchone()

if __name__ == "__main__":
    init_db()
    print("Database initialized.")
