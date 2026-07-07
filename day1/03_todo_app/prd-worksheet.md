# Todo App — PRD Worksheet

## 프로젝트 개요
- 이름: todo-app
- 목표: 간단하고 직관적인 할 일 관리 웹앱 제공. 학습/데모 목적.
- 스택: FastAPI (Python) + SQLite + Static HTML/CSS/JS (fetch)

## 주요 사용자/페르소나
- 개인 사용자: 빠르게 할 일을 기록/확인/완료/삭제하려는 사람
- 개발자: 로컬에서 소스 확인 및 확장하기 쉬운 구조 요구

## 핵심 기능 (MVP)
1. 할 일 추가: 텍스트 입력 후 추가
2. 할 일 목록 조회: 카드 형태로 전체 목록 표시
3. 완료 처리: 체크박스로 완료/미완료 토글
4. 삭제: 항목 삭제

## API 명세
- GET /todos
  - 응답: { "todos": [ { id, title, done, created_at }, ... ] }
- POST /todos
  - 요청: { "title": str }
  - 응답: 생성된 todo 객체
- PATCH /todos/{id}
  - 동작: done 상태 토글
  - 응답: 업데이트된 todo 객체
- DELETE /todos/{id}
  - 동작: 항목 삭제
  - 응답: 204 No Content

## DB 스키마
테이블: todos
- id: INTEGER PRIMARY KEY AUTOINCREMENT
- title: TEXT NOT NULL
- done: INTEGER NOT NULL DEFAULT 0
- created_at: TEXT NOT NULL (ISO 8601)

## 프론트엔드
- 파일: static/index.html (single-page)
- 통신: fetch API로 비동기 호출, 새로고침 없이 UI 업데이트
- 주요 UI 요소:
  - 입력창 + 추가 버튼
  - 카드 리스트 (체크박스, 제목, 생성일, 삭제 버튼)
  - 항목 수 표시

## CORS / 보안
- 개발 환경: 모든 origin 허용(CORS: */*)
- 배포 시: origin 제한, 적절한 에러 핸들링/로깅 추가 권장

## 수락 기준 (Acceptance Criteria)
- 사용자가 새 할 일을 추가하면 목록에 즉시 보인다.
- 체크박스 클릭 시 done 값이 서버에 반영되고 UI가 갱신된다.
- 삭제 버튼 클릭 시 항목이 제거되고 서버 데이터와 일치한다.
- 비어있는 제목으로 추가 시 400 응답 또는 클라이언트 알림 처리된다.
- DB 파일(todos.db)이 앱 실행 디렉토리에 생성된다.

## 테스트 케이스 (간단)
- POST /todos 정상 생성 (유효한 title)
- POST /todos 빈 title -> 400
- GET /todos 반환 형식 및 정렬 확인
- PATCH /todos/{id} 존재하는 id 토글
- PATCH /todos/{id} 존재하지 않는 id -> 404
- DELETE /todos/{id} 정상 삭제 및 204
- CORS 헤더 존재 확인

