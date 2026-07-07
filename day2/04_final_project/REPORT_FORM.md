# 제출용 보고서 양식 — snippo 프로젝트
(요청: "## 양식 구조 (총 6개 섹션, 15개 답변 항목)" 기준으로 채움)

## 1) 프로젝트 개요 (3개 항목)
1. 앱 이름 및 목적  
- snippo: 자주 쓰는 HTML/CSS/JS 마크업 패턴(스니펫)을 브라우저 localStorage에 저장·검색·복사·삭제하는 개인용 스니펫 보관함.

2. 핵심 기능(요약)  
- 스니펫 등록(제목/코드/태그/분류), 목록 조회(최신순), 실시간 검색(제목·태그), 코드 복사(클립보드), 삭제(확인 포함).

3. 기술 스택 및 저장소 방식  
- 프론트엔드: Vite + React (JSX).  
- 상태관리: React useState만 사용.  
- 저장: localStorage (키: `snippo-data`) — useLocalStorage 훅으로 동기화.  
- 스타일: 일반 CSS (src/index.css), 모바일 우선(max-width 500px).  
- 백엔드: 없음 (브라우저 로컬 전용).

## 2) 구현 요약 (3개 항목)
4. 이번 작업에서 구현된 주요 기능  
- 프로젝트 골격(Vite 템플릿), useLocalStorage 훅, SnippetForm/SearchBar/SnippetList/SnippetCard 컴포넌트, 카테고리 탭 및 카드 배지, 복사/삭제 기능, 기본 스타일(Linear-inspired 보라 악센트).

5. 디자인/UX 변경 요약  
- 색상 액센트: 보라(#7c3aed) 적용.  
- 카드에 섀도우와 hover lift, 탭·배지 스타일, 폼/검색과 리스트 사이에 구분선 추가.  
- 모바일 우선 레이아웃 유지.

6. 주요 수정 파일(요약)  
- src/App.jsx, src/hooks/useLocalStorage.js, src/components/{SnippetForm.jsx, SearchBar.jsx, SnippetList.jsx, SnippetCard.jsx}, src/index.css, index.html, package.json.  
- 문서: CONTRIBUTING.md (→ .continue/ 위치로 정리), skills/reporting.md (→ .continue/ 위치로 복사).

## 3) 데이터 및 모델 (2개 항목)
7. 스니펫 데이터 구조(필드)  
- id, title, code, tags (string[]), category (style|markup|script|mixed), createdAt (ISO string).

8. 저장/마이그레이션 관련 메모  
- 기존 항목에 category 필드가 없으면 UI에서 `mixed`로 간주.  
- localStorage parse/ stringify 사용. 쓰기 실패(용량 초과) 시 현재는 콘솔 로그만 발생 — 사용자 알림 추가 권장.

## 4) 사용법(운영/검증) (3개 항목)
9. 로컬 실행 방법(간단)  
- Node.js 설치 → 프로젝트 폴더로 이동: `cd day2/04_final_project` → `npm install` → `npm run dev` → 브라우저에서 Vite가 출력하는 주소 접속(기본 http://localhost:5173).

10. 핵심 사용자 흐름(검증 포인트)  
- 스니펫 등록: 제목·코드·분류·태그 입력 후 저장(제목 필수).  
- 목록 조회: 최신순으로 노출.  
- 검색: 상단 검색창에 입력하면 제목/태그로 실시간 필터.  
- 복사: 카드의 복사 버튼 → navigator.clipboard.writeText 사용, 복사됨 피드백 1.3초.  
- 삭제: 확인 창 후 삭제 및 localStorage 동기화.

11. 수동 테스트 체크리스트(핵심)  
- [ ] 제목 빈값이면 저장 차단.  
- [ ] 등록 후 목록 맨 위에 표시되고 새로고침 시 유지.  
- [ ] 탭 클릭으로 카테고리 필터링 정상.  
- [ ] 복사 버튼으로 클립보드 복사 및 피드백 표시.  
- [ ] 삭제 동작(확인 후 제거) 정상.

## 5) 배포·백업 관련(2개 항목)
12. 빌드 및 배포 방법 요약  
- 빌드: `npm run build` → 결과물은 `dist/`.  
- 추천 호스팅: Vercel (GitHub 연동 → 자동 배포).  
- 프로덕션 빌드 사전 확인: `npm run preview`로 로컬에서 빌드 확인 권장.

13. 데이터 백업/이전 권장 사항  
- localStorage는 브라우저별 저장이므로 내보내기/가져오기(Export/Import) 기능 필요.  
- 배포 전 README에 백업 안내 또는 내보내기 기능 추가 권장(데이터 유실 대비).

## 6) 향후 작업 및 주의사항 (2개 항목)
14. 우선순위 높은 다음 작업(권장 순)  
- README 작성 및 Vercel 배포 준비(30분).  
- localStorage 예외 처리/토스트 알림(쓰기 실패 대비).  
- clipboard 실패 fallback 처리(자동 선택 복사 안내).  
- 기존 스니펫 category 마이그레이션(있다면) 스크립트 추가.

15. 알려진 제한/주의사항  
- 서버 없음: 데이터 동기화나 사용자 간 공유 기능 없음.  
- localStorage 용량 및 브라우저별 차이: 대용량 코드 저장 시 문제 가능.  
- 현재 접근성(aria)은 기본 적용, 키보드 네비게이션(탭 간 화살표 등) 보강 필요.  

---

작성자: (프로젝트 담당자 기입)  
작성일: (작성일 기입)