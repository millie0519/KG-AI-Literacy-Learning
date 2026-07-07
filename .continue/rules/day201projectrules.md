---

description: TODO 앱 API 규칙 초안
---


아래는 제공하신 day2/01_rules_custom_instruction/main.py 파일의 API 규칙(엔드포인트, 입력/출력, 동작) 분석과 개선 제안의 초안입니다. 교육용 초안으로 사용하시기 좋게 정리한 내용입니다.

요약
- 이 앱은 간단한 TODO REST API를 제공. CRUD의 일부(생성, 조회, 토글, 삭제)가 구현되어 있음.
- DB 연산은 외부 모듈 database에 위임: init_db(), get_all_todos(), add_todo(), toggle_done(id), delete_todo(id).
- CORS가 모든 출처/메서드/헤더 허용으로 열려 있고, 정적 파일을 루트("/")에 마운트함.

엔드포인트 분석
1) GET /todos
- Method: GET
- Path: /todos
- 입력: 없음
- 동작: database.get_all_todos() 반환값을 그대로 리턴
- 출력(명시 없음): database.get_all_todos()가 반환하는 자료구조(아마 리스트 형태; 예: [{ "id": int, "title": str, "done": bool }, ...])
- 상태코드: 기본 200 OK

2) POST /todos
- Method: POST
- Path: /todos
- 입력(요청바디): JSON { "title": string } (Pydantic 모델 TodoCreate)
- 동작: database.add_todo(todo.title) 호출
- 출력: {"message": "created"}
- 상태코드: 기본 200 OK (권장: 201 Created)
- 문제/권고: 생성된 리소스의 ID/전체 객체를 반환하지 않음. 실패(예: validation/db 에러) 처리 없음.

3) PATCH /todos/{todo_id}
- Method: PATCH
- Path parameter: todo_id (int)
- 동작: database.toggle_done(todo_id) 호출 (토글 동작)
- 출력: {"message": "updated"}
- 상태코드: 기본 200 OK
- 문제/권고:
  - "토글"은 비결정적(non-idempotent) 동작: PATCH가 적절하긴 하나, REST 관점에서 PATCH는 부분 갱신(body로 변경할 값 제공)이 일반적. 토글은 의도치 않은 동작을 만들 수 있음. 대신 PATCH /todos/{id}에 {"done": true/false}를 받도록 하거나 POST /todos/{id}/toggle 같은 명확한 경로를 사용하는 것이 좋음.
  - 존재하지 않는 id에 대한 404 처리 없음.

4) DELETE /todos/{todo_id}
- Method: DELETE
- Path parameter: todo_id (int)
- 동작: database.delete_todo(todo_id)
- 출력: {"message": "deleted"}
- 상태코드: 기본 200 OK (권장: 204 No Content)
- 문제/권고: 존재하지 않는 id 처리 없음.

공통적 문제 및 개선 권장사항
- 응답 상태코드:
  - POST 생성은 201 Created 권장. 생성 리소스나 Location 헤더 함께 반환 권장.
  - DELETE는 성공 시 204 No Content 권장(본문 불필요).
- 에러 처리:
  - database 함수가 실패하거나 id가 없을 때 HTTPException(404/400 등)을 명시적으로 던져야 함.
- 응답 스키마(문서화):
  - 현재는 OpenAPI에 반환 모델이 불명확. Pydantic response 모델을 만들어 반환하면 클라이언트/문서에 유리.
- PATCH / toggle:
  - 토글 대신 명시적 상태 변경(예: {"done": true})을 권장.
- 인증/권한:
  - 현재 모든 요청에 인증 없음. 실제 환경에서는 인증 또는 적어도 일부 보호 필요.
- CORS:
  - allow_origins=["*"]는 개발용으로는 OK, 운영 환경에서는 제한 권장.
- Static mount("/"):
  - app.mount("/", StaticFiles(directory="static", html=True), name="static") 사용 시 SPA 호스팅 용도로 index.html을 서빙함. 일반적으로 API 라우트(/todos 등)는 계속 작동하지만, 루트에 static을 마운트하면 라우팅 충돌/우선순위를 확인해야 함. 보수적으로는 "/static" 같은 별도 경로에 마운트하거나, 현재처럼 마지막에 마운트해 SPA fallback을 사용하되 API 경로들이 정확히 동작하는지 테스트 권장.
- 동기/비동기:
  - 현재 엔드포인트는 동기 def. DB가 블로킹이면 비동기 서버(uvicorn)를 사용할 때 이벤트 루프 블로킹 우려. DB가 sync라면 그대로도 괜찮지만, 비동기 DB 사용 시 async def + await 권장.

권장 코드 개선 예시(간단히)
- 반환 모델 추가 및 상태코드/오류 처리(짧은 예시):

```python day2/01_rules_custom_instruction/main.py
from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel

# ... 기존 import 및 설정 ...

class TodoOut(BaseModel):
    id: int
    title: str
    done: bool

@app.post("/todos", status_code=status.HTTP_201_CREATED, response_model=TodoOut)
def create_todo(todo: TodoCreate):
    new = database.add_todo(todo.title)  # 가정: 새 객체를 반환(또는 id)
    if not new:
        raise HTTPException(status_code=500, detail="could not create todo")
    return new
```

- PATCH를 명시적 상태 변경으로 바꾸기:

```python day2/01_rules_custom_instruction/main.py
class TodoUpdate(BaseModel):
    done: bool

@app.patch("/todos/{todo_id}", response_model=TodoOut)
def update_todo(todo_id: int, body: TodoUpdate):
    updated = database.set_done(todo_id, body.done)  # 가정: set_done 구현
    if not updated:
        raise HTTPException(status_code=404, detail="todo not found")
    return updated
```

- DELETE에서 204 반환:

```python
from fastapi import Response

@app.delete("/todos/{todo_id}", status_code=204)
def remove_todo(todo_id: int):
    deleted = database.delete_todo(todo_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="todo not found")
    return Response(status_code=204)
```

예시 curl 사용법
- 리스트 조회: curl -s http://localhost:8000/todos
- 생성: curl -X POST -H "Content-Type: application/json" -d '{"title":"buy milk"}' http://localhost:8000/todos
- 토글(현재 구현): curl -X PATCH http://localhost:8000/todos/1
- 삭제: curl -X DELETE http://localhost:8000/todos/1

로컬 테스트 지침

목표: 개발 중에 로컬에서 애플리케이션과 데이터베이스를 안전하게 실행하고, 유닛/통합 테스트를 신속하게 돌릴 수 있도록 검증 절차를 제공한다.

1) 사전 준비
- Python 3.9+ 권장.
- 의존성 설치:

```bash .continue/rules/day201projectrules.md
pip install -r requirements.txt
```

2) 애플리케이션 실행(개발용)
- 기본 실행(빠른 확인):

```bash .continue/rules/day201projectrules.md
uvicorn main:app --reload --host 127.0.0.1 --port 8000
```

- 브라우저에서 OpenAPI 문서 확인: http://127.0.0.1:8000/docs

3) 로컬 DB 설정
- 기본 DB 경로는 database.py에서 정의되어 있음. 테스트용/개발용 DB를 분리하려면 환경변수 사용 권장:

```bash .continue/rules/day201projectrules.md
export TODO_DB_PATH=./tmp/todo_test.db
# Windows (PowerShell)
$env:TODO_DB_PATH = "./tmp/todo_test.db"
```

- in-memory sqlite를 사용해 빠른 테스트 실행(데이터가 프로세스 종료 시 사라짐):
  - 환경변수 또는 database.get_connection()가 지원하면 "":memory:"" 경로 사용.

4) 유닛/통합 테스트 실행
- pytest 사용 권장. 예시 명령:

```bash .continue/rules/day201projectrules.md
pytest -q
```

- 테스트는 다음 원칙을 따를 것:
  - database 모듈은 테스트 전용 DB(임시 파일 또는 in-memory)로 초기화.
  - API 테스트는 fastapi.TestClient를 사용해 엔드포인트 동작(성공/실패 사례)을 확인.
  - DB 상태가 테스트 간에 격리되도록 fixture로 setup/teardown 수행.

예시 테스트(간단)

```python day2/01_rules_custom_instruction/tests/test_api.py
from fastapi.testclient import TestClient
import os
import tempfile
import database
from main import app

client = TestClient(app)

def setup_function():
    # 임시 DB 경로 설정 및 초기화
    db_fd, db_path = tempfile.mkstemp()
    os.close(db_fd)
    os.environ["TODO_DB_PATH"] = db_path
    database.init_db()

def teardown_function():
    # 테스트용 DB 파일 제거
    db_path = os.environ.get("TODO_DB_PATH")
    if db_path and os.path.exists(db_path):
        os.remove(db_path)

def test_create_and_list_todo():
    resp = client.post("/todos", json={"title": "test item"})
    assert resp.status_code == 201
    data = resp.json()
    assert data["title"] == "test item" or "id" in data

    resp = client.get("/todos")
    assert resp.status_code == 200
    todos = resp.json()
    assert len(todos) >= 1
```

5) 빠른 수동 확인(curl)
- 생성:

```bash .continue/rules/day201projectrules.md
curl -s -X POST -H "Content-Type: application/json" -d '{"title":"buy milk"}' http://127.0.0.1:8000/todos
```

- 목록 조회:

```bash .continue/rules/day201projectrules.md
curl -s http://127.0.0.1:8000/todos
```

6) 문제 발생 시 디버깅 팁
- 로그 레벨을 DEBUG로 올려서 원인 추적(uvicorn 실행 시 --log-level debug).
- DB 관련 에러는 DB 파일 권한, 경로, 환경변수(TODO_DB_PATH) 확인.
- 테스트에서 발생하는 DB 격리 문제는 fixture에서 초기화/삭제 로직을 점검.

마무리(우선 순위 제안)
1. 존재하지 않는 리소스(404)에 대한 명시적 처리 추가.
2. POST에 201 반환, 생성된 리소스(또는 id) 반환.
3. PATCH 설계 재검토(토글 대신 명시적 변경 권장).
4. 응답 모델(Pydantic) 정의 및 OpenAPI 문서화 개선.
5. 운영 전 CORS와 정적 파일 마운트 설정 재검토, 인증 도입 검토.

원하시면 제가 위 개선사항을 반영한 구체적 코드 패치(파일 수정)를 만들어 드릴게요. 어떤 개선부터 적용할지 알려주세요.