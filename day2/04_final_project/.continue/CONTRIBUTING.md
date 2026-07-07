# CONTRIBUTING / 개발 가이드 (snippo)

이 문서는 현재 프로젝트 상태 요약과 향후 수정·확장 시 참고할 지침을 담습니다. 로컬에서 빠르게 개발을 이어가거나, 다른 사람에게 인수인계할 때 참고하세요.

---

## 프로젝트 개요 (요약)
- 앱명: snippo — 브라우저 localStorage 기반 개인 스니펫 저장소 (Vite + React)
- 핵심 기능(v1): 스니펫 등록, 목록조회, 검색(제목/태그), 복사(클립보드), 삭제
- 데이터 저장: localStorage (키: `snippo-data`)
- 디자인: 모바일 우선 / Linear-inspired 보라(#7c3aed) 악센트
- 스킬(보고서 템플릿): `skills/reporting.md` 에 보관

---

## 실행 방법 (로컬)
1. Node.js 설치 (권장: nvm 사용)
2. 프로젝트 루트로 이동
   ```bash
   cd day2/04_final_project
   npm install
   npm run dev
   ```
3. 개발 서버 접근: Vite가 알려주는 URL (기본 http://localhost:5173)

---

## 주요 파일/폴더 구조
- index.html
- package.json
- src/
  - main.jsx         : 앱 진입점
  - App.jsx          : 전체 레이아웃, 상태 관리(스니펫 배열, 검색어, 카테고리)
  - index.css        : 전역 스타일(색상 변수, 컴포넌트 스타일)
  - hooks/
    - useLocalStorage.js : localStorage 연동 훅 (state <-> localStorage 동기화)
  - components/
    - SnippetForm.jsx : 등록 폼 (제목, 코드, 태그, 분류(select))
    - SearchBar.jsx   : 검색 입력
    - SnippetList.jsx : 필터링된 목록 렌더링 / 빈 상태 처리
    - SnippetCard.jsx : 개별 카드(미리보기, 복사, 삭제, 카테고리 배지)
- skills/
  - reporting.md     : 프로젝트 전용 스킬 템플릿(보고서)
- CONTRIBUTING.md   : 이 파일

---

## 데이터 모델(스니펫)
각 스니펫 객체 예:
```json
{
  "id": "crypto.randomUUID()",
  "title": "예시 제목",
  "code": "<script>...</script>",
  "tags": ["swiper","js"],
  "category": "style" | "markup" | "script" | "mixed",
  "createdAt": "ISO timestamp"
}
```
- 기존에 category가 없는 항목은 UI에서 `mixed`로 간주합니다.

---

## useLocalStorage 훅 요약
- 파일: src/hooks/useLocalStorage.js
- API: `const [state, setState, remove] = useLocalStorage(key, initialValue)`
- 특징:
  - 초기값은 localStorage에서 파싱하여 로딩(에러 시 initialValue 사용)
  - 상태 변경 시 JSON.stringify로 저장
  - setState는 함수형 업데이트를 지원
  - remove(): localStorage 항목 삭제 및 상태 초기화
- 주의: localStorage 쓰기 실패(용량 초과 등)는 콘솔에 에러 로그를 남깁니다. 사용자 피드백 추가 권장.

---

## UI / 스타일 가이드
- 색상 변수:
  - --accent: #7c3aed (보라)
  - --bg, --card, --muted 등은 index.css 상단에서 관리
- 기본 원칙:
  - 모바일 우선 (max-width 500px)
  - 컴포넌트 단위로 스타일 유지(파일: src/index.css)
  - 카드에 subtle shadow와 hover lift 적용
  - 코드 미리보기: monospace, white-space: pre-wrap, overflow:auto
- 탭/배지:
  - 탭은 App.jsx에서 CATEGORIES 상수로 관리
  - 카테고리 배지는 SnippetCard.jsx에서 렌더

---

## 접근성(간단)
- 입력요소와 버튼에 aria-label 적용되어 있음.
- 탭은 role="tablist"/role="tab" 속성을 사용함(추가 개선 권장: keyboard arrow navigation, aria-controls).
- 포커스 스타일 존재(보라색 outline). 고대비 모드 고려 시 색 대비 점검 필요.

---

## 기능 추가 / 수정 지침
1. 새로운 필드 추가 시
   - 스토리지 포맷 변경 고려(마이그레이션): 기존 항목에 기본값 적용 로직 추가 권장
   - UI에서 입력/렌더링/검색에 반영

2. 카테고리/탭 변경
   - CATEGORIES 상수(App.jsx)에 항목 추가
   - SnippetForm의 select 옵션과 SnippetCard의 CATEGORY_LABELS 매핑도 동기화

3. 성능/대량 데이터
   - 항목이 매우 많으면 가상화(react-window) 또는 페이징/더보기 도입 권장
   - 리스트 렌더 최적화 시 key와 얕은 비교(React.memo 등) 고려

4. 오류/예외 처리
   - navigator.clipboard 거부 시 fallback(예: textarea 선택 복사 안내) 제공
   - localStorage 쓰기 실패 시 사용자 알림(간단 토스트) 구현 권장

---

## 테스트 및 QA
- 수동 체크리스트:
  - 스니펫 등록 → 목록 맨 위 노출
  - 새로고침 시 데이터 유지
  - 검색(제목/태그) 필터링 정상
  - 카테고리 탭으로 필터링 정상
  - 복사(clipboard) 동작 + 피드백
  - 삭제(확인) 동작
- 자동화(권장):
  - React Testing Library / vitest로 핵심 플로우(등록/필터/복사 모킹) 테스트 추가

---

## 배포(간단)
- 빌드: `npm run build` → 결과물은 `dist/`
- 추천 호스팅: Vercel — GitHub 연동 후 자동 배포
- 빌드 명령: `npm run build`
- 배포 전 점검:
  - 로컬에서 프로덕션 빌드 테스트(가능하면 `npm run preview`)
  - localStorage 관련 초기화/마이그레이션 문구 확인

---

## Git/브랜치 전략(권장)
- main: 배포 가능한 상태 유지
- feature/<name>: 기능 단위 브랜치
- 커밋 메시지: `feat:`, `fix:`, `chore:` 등 Conventional Commits 스타일 권장
- PR: 변경 목적/파일 목록/테스트 체크리스트 포함

---

## 스킬 파일 위치
- 프로젝트 전용 스킬: `day2/04_final_project/skills/` (예: reporting.md)
- 민감정보 보관 금지

---

## 기타 메모 / TODO (현재 우선순위)
- [ ] localStorage 쓰기 실패 토스트 구현
- [ ] 기존 스니펫에 category 기본값 일괄 적용 스크립트(또는 로드 시 처리)
- [ ] README.md 작성 및 Vercel 배포
- [ ] (옵션) 코드 하이라이팅(Prism.js) v2로 고려

---

필요하면 이 파일을 기반으로 PR 템플릿, README 초안, 또는 자동화 스크립트(마이그레이션/백업)를 바로 생성해 드리겠습니다.