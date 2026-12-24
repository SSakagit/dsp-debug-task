import sqlite3

DB_NAME = "todo.db"


def _connect():
    try:
        return sqlite3.connect(DB_NAME)
    except sqlite3.Error as e:
        raise RuntimeError(f"データベースに接続できませんでした: {e}") from e


def init_db():
    conn = _connect()
    try:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS todos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                done INTEGER NOT NULL DEFAULT 0,
                due_date TEXT
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )
        """)

        count = conn.execute("SELECT COUNT(*) FROM todos").fetchone()[0]
        if count == 0:
            conn.executemany(
                "INSERT INTO todos (title, done, due_date) VALUES (?, ?, ?)",
                [
                    ("牛乳を買う", 0, "2026-11-10"),
                    ("宿題をする", 0, "2026-11-06"),
                    ("部屋を掃除する", 1, "2026-11-01"),
                ],
            )

        user_count = conn.execute("SELECT COUNT(*) FROM users").fetchone()[0]
        if user_count == 0:
            conn.execute(
                "INSERT INTO users (username, password) VALUES (?, ?)",
                ("admin", "admin"),
            )

        conn.commit()
    finally:
        conn.close()


def get_db():
    conn = _connect()
    conn.row_factory = sqlite3.Row
    return conn
