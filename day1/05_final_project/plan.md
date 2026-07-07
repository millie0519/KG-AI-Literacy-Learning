# 구현 계획: 퍼블리싱 수정 가이드 with 챗봇 (Planning / Roadmap)

작성일: 2026-07-06  
위치: day1/05_final_project/plan.md

요약(한줄)
- 먼저 레포/개발 환경을 세팅 → 백엔드 핵심(LLM 연동 + 변환 로직) → 프론트엔드 간단 UI → 통합 및 검증 → 패치/스크립트와 테스트 → 문서화/배포 준비 순으로 진행합니다.

1) 전체 단계 개요 (우선순위 높은 순)
- Phase 0: 준비(레포 및 환경)
- Phase 1: 백엔드 기본 골격 + LLM 호출 래퍼 + 프롬프트 템플릿
- Phase 2: 변환 엔진 (요청 파싱, 이미지 버전 처리, 스니펫/정규식 생성)
- Phase 3: 프론트엔드 최소 UI(요청 입력 + 결과 표시)
- Phase 4: 통합 및 샘플 워크플로우(엔드투엔드)
- Phase 5: 패치/스크립트 생성(패치 다운로드, Node/sed 예제)
- Phase 6: 테스트/검증 및 문서화
- Phase 7: Optional(향후) — GitHub PR 자동화, 이미지 업로드/최적화, 스크린샷 비교

2) 세부 작업 항목, 시간 추정, 산출물, 수용기준

Phase 0 — 준비 (0.5–1.0h)
- 작업
  - 폴더 구조/파일 템플릿 생성 (package.json, README, .env.example, PRD.md 이미 존재)
  - 브랜치 전략 정의 (feature/mvp)
  - 개발 툴 설치 안내( Node, npm, .env 세팅 )
- 산출물: 초기 repo scaffold, .env.example, 실행 가이드(README)
- 수용기준: npm run dev로 서버 + 프론트가 기본적으로 기동(더미 응답)할 수 있음

Phase 1 — 백엔드 기본 + LLM 래퍼 (2–3h)
- 작업
  - Express 서버 골격 (POST /api/v1/analyze, /api/v1/generate-patch)
  - llmClient 모듈(환경변수로 API 키 사용, 응답 래핑)
  - promptTemplates: 한국어 입력 → 구조화된 출력(요약, snippets, regex, commands) 포맷 정의
  - 간단한 핸들러로 LLM 호출 흐름 구현(입력 검증, 에러처리)
- 산출물: backend/index.js, routes/analyze.js, backend/lib/llmClient.js, promptTemplates.js
- 수용기준:
  - POST /api/v1/analyze에 샘플 요청 보내면 LLM 응답을 정해진 JSON 스키마로 래핑해서 반환

Phase 2 — 변환 엔진(요청 파싱 + 이미지 버전 처리) (3–4h)
- 작업
  - parser.js: 자연어에서 파일 경로/이미지 파일명/옵션(덮어쓰기/증분) 기본 추출(정규 표현식 + 룰베이스)
  - transform.js: 핵심 로직 — 입력(파일 컨텍스트 또는 단순 파일명) → snippets, regexRules, commands, metadata 생성
    - 이미지 버전 처리: (1) overwrite: filename?vN (2) increment: 기존 ?vX → ?v(X+1)
    - 적용 대상: img[src], url("..."), inline style, data-src
  - 유닛테스트(transform.test.js) : 여러 경우(경로 포함, 기존 ?v1 있음, 여러 확장자 등)
- 산출물: backend/lib/parser.js, backend/lib/transform.js, tests/
- 수용기준:
  - 입력 예시(붙여넣기 코드 + 옵션)를 넣으면 expected before/after 스니펫 및 regex 반환
  - imageVersionApplied 메타데이터에 정확한 결과(예: img_02.jpg?v2) 표기

Phase 3 — 프론트엔드 최소 UI (2–3h)
- 작업
  - RequestForm: 자연어 입력, code paste 영역, 옵션 토글(덮어쓰기/증분), submit 버튼
  - ResultView: summary, 파일별 before/after 코드 탭, regex/command 복사 버튼, commit message, checklist
  - 연결: RequestForm → POST /api/v1/analyze → ResultView에 표시
- 산출물: frontend/src/components/{RequestForm,ResultView}.jsx, 간단한 스타일
- 수용기준:
  - 사용자가 텍스트/코드 붙여넣고 submit하면 결과가 표시되고 복사 버튼이 동작

Phase 4 — 엔드투엔드 통합 및 테스트(1.5–2h)
- 작업
  - 실제 예시(샘플 컨텍스트 파일들)로 워크플로우 점검
  - LLM 프롬프트 조정(출력 포맷 고정), 에러 케이스 처리
  - 응답 포맷 유효성 검사
- 산출물: sample_request_1.json, sample_context_event.html, 튜닝된 promptTemplates
- 수용기준:
  - 5개의 샘플 시나리오에서 시스템이 각기 기대한 before/after를 생성(수동 검사)

Phase 5 — 패치/스크립트 및 다운로드 기능 (1–2h)
- 작업
  - generate-patch: snippets → unified diff 생성 (jsdiff) 및 다운로드용 텍스트 반환
  - scripts/updateImageVersion.js 샘플(로컬에서 실행 가능)
  - sed/awk 예시 출력 템플릿
- 산출물: backend/routes/patch.js, scripts/updateImageVersion.js
- 수용기준:
  - UI에서 “패치 다운로드” 클릭 시 .patch 파일 생성 내용이 예상과 일치

Phase 6 — 테스트/문서화/배포 준비 (1–2h)
- 작업
  - 단위 테스트(transform), 통합 시나리오 3개(수동/자동)
  - README에 사용법/주의사항 추가(.env, LLM 키, 안전 팁)
  - .env.example 업데이트
- 산출물: tests/, README.md 업데이트, PR checklist
- 수용기준:
  - 테스트 통과, README로 초보 사용자가 로컬에서 실행 가능

Phase 7 — Optional (향후)
- GitHub 연동 PR 자동화 (OAuth, 토큰 필요)
- 이미지 업로드 + 자동 리사이즈/업로드 (CDN)
- 변경 전/후 자동 스크린샷 및 시각적 리그레션 리포트

3) 우선순위(최소 실행 가능한 MVP)
- 필수: Phase0 + Phase1 + Phase2 + Phase3 + Phase4
- 그 다음: Phase5(패치 생성) + Phase6(테스트/문서)
- Optional: Phase7

4) 위험 및 완화책
- 위험: LLM 출력 불안정(포맷/정확성)
  - 완화: 프롬프트에 strict JSON schema 유도, 응답 파싱/검증 로직 추가, 사람이 최종 검토하도록 UX 설계
- 위험: 정규식의 오탐(다른 파일명/유사 패턴 변경)
  - 완화: HTML 파싱(cheerio)로 img[src] 등 구조적 변경 우선, 정규식은 보조로 사용
- 위험: 파일 직접 적용 시 데이터 손상
  - 완화: 패치 생성만 제공하고 자동 적용은 옵트인, 적용 전 백업/브랜치 사용 안내
- 위험: 보안(LLM 키, GitHub 토큰)
  - 완화: .env + CI 비밀 관리, 로깅에 민감정보 제외

5) 테스트 사례(샘플)
- 케이스 A: /assets/img/img_02.jpg → 기존 없음 → overwrite v2
- 케이스 B: /assets/img/img_02.jpg?v1 → increment → 결과 ?v2
- 케이스 C: CSS background-image("/assets/img/img_02.jpg") → 변경
- 케이스 D: data-src="/assets/img/img_02.jpg?foo=bar" → 경로만 찾아 변경(쿼리 보존 정책 문서화 필요)
- 케이스 E: 여러 파일에 동시에 존재 → generate-patch 생성 및 검토

6) 산출물(각 단계 완료 시)
- 초기 scaffold + README
- API endpoints (analyze, generate-patch)
- transform engine + unit tests
- frontend UI(요청/결과)
- scripts/updateImageVersion.js
- PRD.md, 샘플 요청/출력, 사용자 가이드(README)

7) 권장 스프린트/타임라인 제안 (하루 작업 기준)
- 하루(대략 8시간)로 집중할 경우(목표: MVP 데모)
  - 오전(4h): Phase0(1h) + Phase1(3h)
  - 점심
  - 오후(4h): Phase2(2h) + Phase3(1.5h) + Phase4(0.5h)
  - 다음 날: Phase5 + Phase6 + 문서화

8) 다음 행보(제가 도와드릴 수 있는 부분)
- 원하면 저는 위 로드맵을 바탕으로 초기 파일(backend/ frontend scaffold, scripts 등) 생성 코드를 제안해 드릴게요.  
  - 직접 파일을 워크스페이스에 적용하려면 Agent Mode로 전환하거나 Apply 버튼을 사용하시면 제가 파일을 추가/편집할 수 있습니다.
- 또는 우선 “첫 작업”으로 어떤 것을 해줄지(예: backend skeleton 생성 / transform.js 구현 / 프론트폼 UI 생성 등) 골라 주세요. 선택하시면 그 작업에 필요한 구체적 파일 목록과 초기 코드를 제공하겠습니다.

---

끝.