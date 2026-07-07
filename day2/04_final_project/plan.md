# 스니포(v1) 구현 계획서 — plan.md

목표
- PRD(스니포)의 v1 핵심 5개 기능을 빠르게 구현하여 배포 가능한 SPA를 만든다.
  핵심 기능: 스니펫 등록, 목록 조회, 검색(제목/태그), 복사(클립보드), 삭제.
- 기술 스택: Vite + React, localStorage, 일반 CSS(모바일 우선).

요약(원페이지)
- 방식: 점진적(동작하는 최소 기능 → 기능 추가 → 스타일링 → 테스트 → 배포)
- 예상 소요: 1~2일(집중 작업 기준)
- 우선순위: 1) 동작하는 저장/불러오기 2) 검색/복사/삭제 3) 스타일 4) 엣지케이스/테스트 5) 배포

작업 단계(세부)

1) 프로젝트 초기화 및 환경 준비 (0.5 ~ 1h)
- 작업
  - Vite 생성: `npm create vite@latest snippo -- --template react`
  - 불필요 샘플 제거, git 초기화
  - 기본 파일 골격 생성:
    - src/main.jsx, src/App.jsx
    - src/index.css
    - src/hooks/useLocalStorage.js
    - src/components/{SnippetForm.jsx, SearchBar.jsx, SnippetList.jsx, SnippetCard.jsx}
- 완료 기준
  - `npm run dev`로 빈 App 표시 가능
  - 첫 커밋: feat: init project

2) 데이터 계층: useLocalStorage 훅 작성 (0.5 ~ 1h)
- 요구사항
  - localStorage 키: `snippo-data`
  - 훅 API: `[value, setValue] = useLocalStorage(key, initialValue)`
  - JSON parse/stringify, 예외 처리, useEffect로 동기화
  - setValue는 함수형 업데이트 지원
- 완료 기준
  - 새로고침해도 상태가 유지되는 간단 예제 확인

3) 기본 CRUD UI — 등록, 목록 렌더링 (2 ~ 3h)
- 작업
  - SnippetForm: title, code(textarea), tags(쉼표로 입력)
  - id: `crypto.randomUUID()`, createdAt: `new Date().toISOString()`
  - App: useLocalStorage로 state 관리, 새 스니펫은 목록 맨 앞에 추가
  - SnippetList / SnippetCard: 제목·태그·코드(미리보기 2~3줄)
  - 유효성: 제목 비어있으면 저장 금지
- 완료 기준
  - 등록 → 목록 맨 위 노출, 새로고침 보존

4) 검색 필터 (실시간) (0.5 ~ 1h)
- 작업
  - SearchBar 컴포넌트(입력값 상위로 전달)
  - 필터링 로직: 제목 포함 OR tags 배열의 요소 중 하나가 포함 (대소문자 무시)
- 완료 기준
  - 입력 즉시 필터링 작동

5) 복사 기능 + 피드백 (0.5 ~ 1h)
- 작업
  - navigator.clipboard.writeText(snippet.code)
  - 복사 성공 시 버튼 텍스트/툴팁이 "복사됨"으로 1.2~1.5s 동안 표시
  - 실패 시 알림 처리
- 완료 기준
  - 복사 후 클립보드 반영 + 피드백

6) 삭제 기능 + 확인 (0.25 ~ 0.5h)
- 작업
  - [삭제] 버튼 → `window.confirm` 또는 간단 모달로 확인 → 삭제
  - localStorage 동기화
- 완료 기준
  - 삭제 후 목록 제거 및 새로고침해도 반영

7) 스타일링(모바일 우선) & 접근성 기초 (1 ~ 2h)
- 작업
  - index.css: 모바일 우선, max-width: 500px, 중앙 정렬 데스크톱 대응
  - 카드/버튼/입력 디자인, 코드 영역에 monospace 및 white-space: pre-wrap
  - aria-label 등 접근성 기본 적용
- 완료 기준
  - 모바일 레이아웃 가독성 확보, 데스크톱 중앙 정렬

8) 엣지케이스 보완 및 정책 (0.5 ~ 1h)
- 작업
  - 태그 파싱: split(',') 후 trim, 빈값·중복 제거
  - localStorage 예외(용량 초과) 시 사용자에게 안내
  - 긴 코드(수천 줄)에 대한 렌더 최적화(미리보기만 렌더)
  - 빈 목록 상태 안내 UI 추가
- 완료 기준
  - 태그/저장 예외 처리 및 사용자 가이드 존재

9) 간단한 자동화 테스트(선택) (1 ~ 2h)
- 작업
  - React Testing Library로 핵심 흐름 테스트(등록·목록·검색·복사 동작 모킹)
  - Vite 템플릿에 맞는 테스트 설정
- 완료 기준
  - 핵심 시나리오 2~3개 통과

10) 배포 준비 & 배포 (0.5 ~ 1h)
- 작업
  - package.json 점검, Github 리포 생성 및 푸시
  - Vercel 연결 및 배포 확인
- 완료 기준
  - 프로덕션 URL에서 앱 동작 확인

브랜치/커밋 전략(권장)
- main: 항상 배포 가능한 상태
- feature/init
- feature/storage-hook
- feature/crud-ui
- feature/search-copy-delete
- feature/styles
- feature/tests
- 커밋 단위: 작고 의미 있는 변경(예: feat: add SnippetForm)

구현 상세 사양(요약)
- Snippet 모델
  - id: crypto.randomUUID()
  - title: string (trim, 필수)
  - code: string
  - tags: string[] (입력: "a, b" → ["a","b"])
  - createdAt: ISO string
- useLocalStorage
  - [items, setItems] 형태
  - 내부 try/catch 및 functional update 지원
- 검색
  - q = q.trim().toLowerCase()
  - match if title.includes(q) || tags.some(t => t.toLowerCase().includes(q))
- 복사 피드백
  - 각 카드별 로컬 state `copied` boolean, setTimeout으로 복구

수동 테스트 체크리스트
- [ ] 스니펫 생성 후 목록 맨 위 노출
- [ ] 새로고침해도 데이터 유지(localStorage)
- [ ] 검색(제목/태그)로 필터링
- [ ] 복사 버튼 작동 및 "복사됨" 피드백
- [ ] 삭제 확인 후 제거
- [ ] 제목 빈값 저장 차단
- [ ] 태그 공백/중복 제거
- [ ] 긴 코드 처리 성능 확인
- [ ] clipboard API 실패 케이스 처리
- [ ] 버튼에 aria-label 적용 및 모바일 터치 영역 확보

우선순위(빠른 배포용)
1. init + useLocalStorage + 최소 등록/목록
2. 검색 + 복사 + 삭제
3. 스타일(모바일 우선)
4. 엣지케이스/테스트
5. Vercel 배포

다음 단계 제안
- 원하시면, 위 작업 순서대로 실제 파일(components/hooks 등)을 생성하고 기본 구현을 커밋 단위 패치로 만들어 드리겠습니다.
- 어느 단계부터 진행할까요?