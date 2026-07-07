# PRD: 퍼블리싱 수정 가이드 with 챗봇 (Publishing Edit Guide Chatbot)

작성일: 2026-07-06  
저장 위치: day1/05_final_project/PRD.md

---

## 1. 프로젝트 개요
- 프로젝트명: 퍼블리싱 수정 가이드 with 챗봇
- 목표: 비개발자 또는 퍼블리싱 담당자가 자연어로 "배너 교체", "이미지 교체" 같은 요청을 입력하면, 챗봇이 해당 변경에 필요한 파일/코드 스니펫(HTML/CSS/JS), 이미지 권장 규격, 정규식/명령어(예: sed), 권장 커밋 메시지 및 배포 체크리스트 등을 자동 생성해 주어 실제 수정 작업을 안전하고 빠르게 수행할 수 있도록 돕는다.
- 범위(오늘의 MVP 기준, day1/05_final_project):
  - 한국어 자연어 요청을 받아서 변경 대상 식별, 적용 가능한 HTML/CSS 스니펫 생성
  - 이미지 재업로드 표기를 위한 버전 파라미터 처리 (예: img_02.jpg → img_02.jpg?v2). 기존 ?v숫자가 있으면 덮어쓰기(기본) 또는 증분(+1) 옵션 지원
  - 결과를 사람이 확인 가능한 형태(변경 전/후 스니펫, 정규식, sed/Node 명령, 권장 커밋 메시지, 체크리스트)로 출력
  - 간단한 프론트엔드 UI(입력 폼 + 결과창) 및 백엔드 LLM 라우팅(API)

---

## 2. 핵심 기능 (우선순위)
1. 요청 파싱 및 대상 식별
   - 자연어에서 파일/컴포넌트(예: /pages/event.html, .hero-banner) 추출
2. 코드 스니펫 생성
   - HTML/CSS/JS 변경 스니펫(변경 전/후) 출력
3. 이미지 버전 파라미터 처리
   - 사용자가 입력한 이미지 파일명에 대해 ?vN 파라미터를 추가
   - 옵션: overwrite(기본) / increment(+1)
   - 적용 범위: img[src], CSS url(), inline style, data-src 등
4. 적용 방법 안내
   - 정규식, sed/Node 명령, unified diff(또는 patch 형식) 제공
5. 커밋 메시지 / 배포 체크리스트 생성
6. 간단한 UI: 요청 입력, 코드 붙여넣기 영역, 옵션 토글, 결과 보기(스니펫 + 명령어)
7. (확장) 파일 직접 패치/PR 생성(GitHub API 연동) — 향후

---

## 3. API 명세 및 화면 구성

### 3-1. API (초안)
- POST /api/v1/analyze
  - 설명: 자연어 요청 + (선택) 코드 컨텍스트를 받아 변경 요약과 제안 스니펫을 반환
  - 요청 바디 (application/json):
    - lang: "ko" (기본)
    - requestText: string (예: "img_02.jpg를 v2로 변경해줘. 덮어쓰기")
    - contextFiles?: [{ path: string, content: string }] (선택)
    - options?: { imageVersionMode?: "overwrite" | "increment", targets?: ["html","css","js"] }
  - 응답 (application/json):
    - summary: string
    - targets: [{ path?: string, selector?: string }]
    - snippets: [{ file: string, before?: string, after: string, diff?: string }]
    - regexRules: [{ description: string, pattern: string, replacement: string }]
    - commands: { sed?: string, nodeScript?: string }
    - commitMessage: string
    - checklist: string[]
    - metadata: { imageVersionApplied?: string } (예: "img_02.jpg?v2")
- POST /api/v1/generate-patch
  - 설명: snippets를 받아 unified diff 또는 patch 파일 생성(다운로드용)
  - 요청: snippets
  - 응답: { patchText: string, downloadUrl?: string }

### 3-2. 화면 구성 (UI 흐름)
- 화면 A: 요청 입력 페이지
  - 입력 필드: 자연어 요청 텍스트
  - 코드 붙여넣기 영역(복수 파일 컨텍스트 허용)
  - 옵션: 이미지 버전 모드(덮어쓰기 / 증분), 변경 범위(.html/.css/.js 선택)
  - 제출 버튼: "가이드 생성"

- 화면 B: 결과 페이지 / 패널
  - 요약(변경 요약)
  - 변경 전/후 스니펫(파일별 탭)
  - 정규식/치환 규칙(복사 버튼)
  - 실행 명령(예: sed 명령, Node 스크립트)
  - 권장 커밋 메시지, 배포 체크리스트
  - 버튼: "패치 다운로드(.patch)", "커밋 메시지 복사", "PR 생성(옵션)"

- 화면 C: 설정/도움말
  - 요청 템플릿(복사용)
  - 이미지 버전 규칙 설명(덮어쓰기 vs 증분 예시)
  - 안전 팁(백업, 브랜치 사용 등)

---

## 4. 기술 요구사항
- 백엔드
  - Node.js (16+) + Express 또는 Fastify
  - LLM 연동: OpenAI API 등 (프롬프트 템플릿으로 한국어 최적화)
  - HTML parsing: cheerio (정밀 변경용)
  - Diff/patch 생성: jsdiff 또는 diff 라이브러리
  - Optional: GitHub API 클라이언트(직접 PR 생성 시)
- 프론트엔드
  - React (Vite) 또는 간단한 HTML/Vanilla JS
  - 코드 뷰어: highlight.js 또는 Prism, diff 뷰어 라이브러리
- 스크립트/유틸
  - Node 스크립트 예시: scripts/updateImageVersion.js (파일 시스템에서 정규식 기반 치환)
- 보안/운영
  - API 키(LLM, GitHub) 환경변수로 관리
  - 입력 크기/레이트 리밋, 사용자 입력 검증
  - 로깅 및 에러 추적
- 로컬 개발 편의성
  - dev 서버 명령: npm run dev (frontend + backend 프록시)
  - 테스트 케이스: 주요 변환 규칙(unit tests)
- 국제화
  - 기본 언어: 한국어 (ko)
- 품질 기준(성공 지표)
  - 평균 요청 → 가이드 생성 시간 < 1분(LLM 응답 포함)
  - 1차 사용자 테스트에서 제안 가이드의 80%가 실무에 유용하다고 평가
  - 자동 생성 스니펫 적용 시 빌드/런타임 에러 비율 저감(추후 측정)

---

## 5. 파일 구조 (초안) — 위치: day1/05_final_project
- README.md (프로젝트 개요 및 실행 방법)
- PRD.md (이 파일)
- package.json
- /backend
  - index.js (Express 서버 진입점)
  - /routes
    - analyze.js (POST /api/v1/analyze)
    - patch.js (POST /api/v1/generate-patch)
  - /lib
    - llmClient.js (LLM 호출 래퍼)
    - promptTemplates.js (한국어 프롬프트 템플릿)
    - parser.js (요청 파싱, 파일/셀렉터 추출)
    - transform.js (정규식/치환 규칙 생성)
- /frontend
  - index.html
  - src/main.jsx (React 진입)
  - src/App.jsx (페이지 라우팅: RequestForm, ResultView, Settings)
  - src/components/RequestForm.jsx
  - src/components/ResultView.jsx (diff 뷰어, 스니펫 복사 버튼)
- /scripts
  - updateImageVersion.js (Node: 프로젝트 파일에서 이미지 버전 치환—예시 스크립트)
  - applyPatch.js (옵션: patch 적용 도구)
- /examples
  - sample_request_1.json
  - sample_context_event.html
- .env.example (LLM_API_KEY, GITHUB_TOKEN...)
- tests/
  - transform.test.js

파일별 간략 설명:
- backend/lib/transform.js: image version 처리 규칙(덮어쓰기/증분)과 정규식 생성 담당.
- scripts/updateImageVersion.js: 로컬에서 일괄 치환을 실행하는 예시 스크립트(사용자 직접 실행용).
- frontend/src/components/ResultView.jsx: 변경 전/후 하이라이트, sed/Node 명령 복사 버튼 제공.

---

## 6. MVP 작업 계획 (하루 단위 예시)
- 0.5h: 샘플 자연어 요청 8~10개 수집(대표 시나리오)
- 1h: 프롬프트 템플릿 설계(요청 파싱 + 출력 포맷)
- 1.5h: 백엔드 API: /api/v1/analyze (LLM 호출 라우팅 + 포맷팅)
- 1h: 프론트엔드: 간단한 입력폼 + 결과 뷰(스니펫 텍스트 표시)
- 1h: 이미지 버전 처리(덮어쓰기/증분) 규칙 구현 및 테스트
- 0.5h: 샘플 테스트 및 문서화(README, PRD 업데이트)

---

## 7. 예시 사용 시나리오
- 사용자가 UI에 다음을 입력:
  - 요청: "이벤트 페이지 상단 배너를 새 이미지로 교체했어. 파일명은 img_02.jpg로 재업로드했고 버전은 v2로 표시해줘(덮어쓰기). CSS 배경 이미지와 img 태그 모두 바꿔줘. 관련 파일은 /pages/event.html, /styles/event.css"
  - 컨텍스트: /pages/event.html(관련 스니펫)
- 시스템 응답:
  - 변경 대상 요약: /pages/event.html (.hero-banner img), /styles/event.css (.hero-banner background-image)
  - 이미지 변경 표기: img_02.jpg?v2
  - before/after 스니펫(파일별)
  - regex: /(img_02\.jpg)(\?v\d+)?/g -> '$1?v2'
  - sed 명령 예시: sed -E -i.bak 's|(img_02\.jpg)(\?v[0-9]+)?|\1?v2|g' /path/to/file
  - 권장 커밋 메시지: chore(event): bump img_02.jpg to v2
  - 체크리스트: 이미지 최적화, 모바일 미리보기, 링크 확인, 빌드 확인

---

## 8. 확장 / 향후 계획
- 자동 파일 패치 및 PR 생성(GitHub 연동)
- 이미지 업로드 인터페이스 + 자동 리사이즈/최적화 + CDN 업로드
- 변경 전/후 자동 스크린샷 및 시각적 리그레션 리포트
- 사용자 정의 규칙(프로젝트별 파일 경로 매핑, 컴포넌트 명 규칙) 저장 및 재사용(템플릿)

---

## 9. 메모(안전/운영)
- 파일을 실제로 변경하기 전에는 항상 Git 상태(브랜치 생성/커밋) 권장
- 자동 적용 기능은 옵트인 방식으로 제공(권한/토큰 필요)
- LLM 결과는 제안이며, 적용 전 개발자 리뷰 필요

---

끝.