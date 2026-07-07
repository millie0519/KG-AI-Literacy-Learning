# database.py

import sqlite3
from datetime import datetime
from typing import List, Dict, Optional

DB_PATH = "todos.db"
# timeout (seconds) to wait for locks instead of immediate 'database is locked'
SQLITE_TIMEOUT = 5.0


def get_conn():
    # increase timeout to reduce 'database is locked' under contention
    conn = sqlite3.connect(DB_PATH, timeout=SQLITE_TIMEOUT)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Initialize DB and perform lightweight migrations.

    - Creates the todos table including priority column.
    - Adds helpful indexes.
    - Attempts to enable WAL mode for better concurrency.
    """
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute(
            """
            CREATE TABLE IF NOT EXISTS todos (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                done INTEGER NOT NULL DEFAULT 0,
                created_at TEXT NOT NULL,
                priority TEXT NOT NULL DEFAULT 'medium'
            )
            """
        )
        # indexes for common filters
        cur.execute("CREATE INDEX IF NOT EXISTS idx_todos_priority ON todos(priority)")
        cur.execute("CREATE INDEX IF NOT EXISTS idx_todos_done ON todos(done)")
        # try to set WAL mode and a reasonable synchronous level
        try:
            cur.execute("PRAGMA journal_mode=WAL")
            cur.execute("PRAGMA synchronous=NORMAL")
        except Exception:
            # PRAGMA may be ignored on some builds; safe to continue
            pass
        conn.commit()

        # Backwards-compat: if table existed without priority, ensure column exists
        cur.execute("PRAGMA table_info(todos)")
        cols = [r["name"] for r in cur.fetchall()]
        if "priority" not in cols:
            cur.execute("ALTER TABLE todos ADD COLUMN priority TEXT NOT NULL DEFAULT 'medium'")
            conn.commit()


def _row_to_dict(row: sqlite3.Row) -> Dict:
    # Explicitly map columns
    return {
        "id": row["id"],
        "title": row["title"],
        "done": bool(row["done"]),
        "created_at": row["created_at"],
        "priority": row["priority"] if "priority" in row.keys() else "medium",
    }


def get_all_todos() -> List[Dict]:
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("SELECT id, title, done, created_at, priority FROM todos ORDER BY created_at DESC")
        rows = cur.fetchall()
        return [_row_to_dict(r) for r in rows]


def add_todo(title: str, priority: str = "medium") -> Dict:
    now = datetime.utcnow().isoformat()
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute(
            "INSERT INTO todos (title, done, created_at, priority) VALUES (?, 0, ?, ?)",
            (title, now, priority),
        )
        last_id = cur.lastrowid
        cur.execute("SELECT id, title, done, created_at, priority FROM todos WHERE id = ?", (last_id,))
        row = cur.fetchone()
        return _row_to_dict(row)


def update_todo(todo_id: int, title: Optional[str] = None, priority: Optional[str] = None) -> Optional[Dict]:
    updates = []
    params: List = []
    if title is not None:
        updates.append("title = ?")
        params.append(title)
    if priority is not None:
        updates.append("priority = ?")
        params.append(priority)

    with get_conn() as conn:
        cur = conn.cursor()
        if not updates:
            # nothing to change, return existing row if any
            cur.execute("SELECT id, title, done, created_at, priority FROM todos WHERE id = ?", (todo_id,))
            row = cur.fetchone()
            return _row_to_dict(row) if row else None

        params.append(todo_id)
        cur.execute(f"UPDATE todos SET {', '.join(updates)} WHERE id = ?", params)
        if cur.rowcount == 0:
            return None
        cur.execute("SELECT id, title, done, created_at, priority FROM todos WHERE id = ?", (todo_id,))
        row = cur.fetchone()
        return _row_to_dict(row) if row else None


def toggle_todo(todo_id: int) -> Optional[Dict]:
    with get_conn() as conn:
        cur = conn.cursor()
        # Toggle in a single UPDATE statement, then fetch the row
        cur.execute("UPDATE todos SET done = 1 - done WHERE id = ?", (todo_id,))
        if cur.rowcount == 0:
            return None
        cur.execute("SELECT id, title, done, created_at, priority FROM todos WHERE id = ?", (todo_id,))
        updated = cur.fetchone()
        return _row_to_dict(updated) if updated else None


def delete_todo(todo_id: int) -> bool:
    with get_conn() as conn:
        cur = conn.cursor()
        cur.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
        return cur.rowcount > 0