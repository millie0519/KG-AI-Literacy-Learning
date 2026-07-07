"""
[실습] 버그 찾기 & 수정하기 (수정본)

수정 사항 요약:
- 모든 SQL은 파라미터화된 쿼리 사용 -> SQL Injection 방지
- 모든 DB 연결은 contextlib.closing으로 묶어 명시적으로 close 호출 -> 리소스 누수 방지
- 입력값 검증 추가 (title, todo_id)
- 예외 처리 추가 (sqlite3.Error 처리 및 적절한 예외/에러 메시지)
- get_todo_by_id: None 처리 추가
- mark_done / delete_todo: 변경된 행이 없는 경우 LookupError 발생
"""

import sqlite3
from contextlib import closing


DB_PATH = "todos.db"


# ================================================
# DB 초기화
# ================================================
def init_db():
    with closing(sqlite3.connect(DB_PATH)) as conn:
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS todos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done INTEGER DEFAULT 0
        )
    """)
    conn.commit()
# ================================================
# 할 일 추가
# - SQL Injection 방지: 파라미터화된 쿼리 사용
# - 입력값 검증, 예외 처리 추가
# ================================================
def add_todo(title):
    if not isinstance(title, str) or not title.strip():
        raise ValueError("title must be a non-empty string")

    try:
        with closing(sqlite3.connect(DB_PATH)) as conn:
    cursor = conn.cursor()
            cursor.execute("INSERT INTO todos (title) VALUES (?)", (title.strip(),))
    conn.commit()
            return cursor.lastrowid
    except sqlite3.Error as e:
        # 실제 서비스에서는 로깅을 추가하고, 구체적 에러를 래핑하는 것이 좋음
        raise RuntimeError(f"Database error when adding todo: {e}")
# ================================================
# 전체 조회
# - 커넥션을 닫도록 수정
# - 예외 처리 추가
# ================================================
def get_all_todos():
    try:
        with closing(sqlite3.connect(DB_PATH)) as conn:
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM todos")
            rows = cursor.fetchall()
            return rows
    except sqlite3.Error as e:
        raise RuntimeError(f"Database error when fetching todos: {e}")
# ================================================
# 완료 처리
# - 파라미터 순서 수정 (done, id)
# - done은 1로 설정 (정수)
# - 입력 검증 및 변경된 행 확인
# ================================================
def mark_done(todo_id):
    try:
        todo_id = int(todo_id)
    except (ValueError, TypeError):
        raise ValueError("todo_id must be an integer")

    try:
        with closing(sqlite3.connect(DB_PATH)) as conn:
    cursor = conn.cursor()
            cursor.execute("UPDATE todos SET done = ? WHERE id = ?", (1, todo_id))
    conn.commit()
            if cursor.rowcount == 0:
                raise LookupError(f"No todo found with id={todo_id}")
    except sqlite3.Error as e:
        raise RuntimeError(f"Database error when marking todo done: {e}")
# ================================================
# 삭제
# - 파라미터를 튜플로 전달
# - 입력 검증, 커넥션 종료, 변경된 행 확인
# ================================================
def delete_todo(todo_id):
    try:
        todo_id = int(todo_id)
    except (ValueError, TypeError):
        raise ValueError("todo_id must be an integer")

    try:
        with closing(sqlite3.connect(DB_PATH)) as conn:
    cursor = conn.cursor()
            cursor.execute("DELETE FROM todos WHERE id = ?", (todo_id,))
    conn.commit()
            if cursor.rowcount == 0:
                raise LookupError(f"No todo found with id={todo_id}")
    except sqlite3.Error as e:
        raise RuntimeError(f"Database error when deleting todo: {e}")
# ================================================
# 특정 항목 조회
# - None 처리 추가 (존재하지 않으면 None 반환)
# - 입력 검증, 커넥션 종료
# ================================================
def get_todo_by_id(todo_id):
    try:
        todo_id = int(todo_id)
    except (ValueError, TypeError):
        raise ValueError("todo_id must be an integer")

    try:
        with closing(sqlite3.connect(DB_PATH)) as conn:
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM todos WHERE id = ?", (todo_id,))
    result = cursor.fetchone()
            if result is None:
                return None
            return result  # 튜플 (id, title, done)
    except sqlite3.Error as e:
        raise RuntimeError(f"Database error when fetching todo by id: {e}")
# ================================================
# 실행 (간단한 데모)
# ================================================
if __name__ == "__main__":
    init_db()

    # 데모용 예외 처리
    try:
    add_todo("GitHub Copilot 설치")
    add_todo("버그 찾기 실습")

    todos = get_all_todos()
    for todo in todos:
        print(todo)

    mark_done(1)
    delete_todo(2)
    except Exception as e:
        # 실제 서비스에서는 로깅을 사용하세요.
        print("Error:", e)

