# PRD — 스니포 (snippo)

자주 쓰는 HTML/CSS/JS 마크업 패턴을 저장하고, 검색해서, 원클릭 복사하는 개인용 스니펫 보관함. 서버 없이 브라우저만으로 동작하며, 빠른 완성을 목표로 기능 범위를 최소화한다.

---

## 프로젝트 개요

- **앱 이름**: 스니포 (snippo) — 저장소명 `snippo` (자유롭게 변경 가능)
- **프론트엔드**: **Vite + React** — 처음부터 새로 생성
- **백엔드**: 없음
- **저장소**: **localStorage** — 별도 DB 없이 브라우저에 JSON으로 저장
- **배포**: Vercel
- **프로젝트 생성 및 실행 명령어**:

  ```bash
  # 프로젝트 생성
  npm create vite@latest snippo -- --template react
  cd snippo
  npm install

  # 개발 서버
  npm run dev

  # 프로덕션 빌드
  npm run build
  ```

---

## 핵심 기능 (v1 범위 — 이 5개만)

1. **스니펫 등록** — 제목, 코드(textarea), 태그를 입력하고 [저장] 버튼을 누르면 목록 맨 위에 새 스니펫이 추가된다.
2. **목록 조회** — 앱을 열면 저장된 스니펫이 최신순으로 표시되며, 각 카드에 제목·태그·코드 미리보기(2~3줄)가 보인다.
3. **검색** — 상단 검색창에 입력하면 제목/태그가 매칭되는 스니펫만 실시간으로 필터링된다. (별도 검색 버튼 없음)
4. **복사** — 각 스니펫의 [복사] 버튼을 누르면 코드 전체가 클립보드에 복사되고, "복사됨" 피드백이 잠깐 표시된다.
5. **삭제** — 각 스니펫의 [삭제] 버튼을 누르면 확인 후 목록에서 제거된다. (스와이프 제스처 없이 버튼으로 단순하게)

> 수정 기능은 v2로 미룬다. 필요하면 삭제 후 재등록.

---

## 데이터 구조

localStorage 키 `snippo-data`에 스니펫 배열을 JSON으로 저장한다.

```json
{
  "id": "crypto.randomUUID()로 생성",
  "title": "스와이퍼 RTL 초기화",
  "code": "<script>\n  new Swiper('.swiper', { ... });\n</script>",
  "tags": ["swiper", "asp"],
  "createdAt": "2026-07-07T10:00:00"
}
```

- 분류는 폴더가 아닌 **태그 방식** — 스니펫 하나가 여러 분류(예: swiper이면서 asp)에 속할 수 있도록
- 태그 입력은 쉼표 구분 텍스트 하나로 단순하게 (`"swiper, asp"` → split 후 trim)
- 저장/불러오기는 `JSON.stringify` / `JSON.parse`로 처리 — 코드 안의 따옴표, 백틱, HTML 태그 이스케이프 문제 없음

---

## 기술 요구사항

- **상태 관리**: React `useState`만 사용, 외부 상태 라이브러리 없음
- **localStorage 동기화**: 스니펫 배열이 바뀔 때마다 저장하는 커스텀 훅 `useLocalStorage` 하나로 처리
- **클립보드 복사**: `navigator.clipboard.writeText(code)` 사용
- **XSS 방지**: 코드 표시는 React의 기본 텍스트 렌더링(`{snippet.code}`)만 사용 — 자동 이스케이프됨. `dangerouslySetInnerHTML` 사용 금지
- **모바일 대응**: max-width 500px 모바일 우선 레이아웃 (데스크톱에서는 중앙 정렬)
- **스타일**: 일반 CSS 파일로 작성, CSS 프레임워크 없음
- **통신/CORS**: 해당 없음 — 서버가 없으므로 fetch, CORS 설정 모두 불필요

---

## 파일 구조

```
snippo/
├── index.html
├── package.json
├── vite.config.js
└── src/
    ├── main.jsx
    ├── App.jsx                # 전체 레이아웃, 스니펫 배열 상태 관리
    ├── components/
    │   ├── SnippetForm.jsx    # 등록 폼 (제목/코드/태그)
    │   ├── SearchBar.jsx      # 검색 입력
    │   ├── SnippetList.jsx    # 필터링된 목록 렌더링
    │   └── SnippetCard.jsx    # 개별 카드 (미리보기/복사/삭제)
    ├── hooks/
    │   └── useLocalStorage.js # localStorage 읽기/쓰기 훅
    └── index.css
```

- 필요한 패키지: 없음 (Vite React 템플릿 기본 구성만으로 완성 가능)

---

## v2 이후 (지금은 안 함)

- 코드 하이라이팅 (Prism.js 또는 highlight.js)
- JSON 내보내기/가져오기 — 회사 PC ↔ 집 PC 백업·이동용
- 즐겨찾기 고정
- 스니펫 수정 기능
- PWA 설정 (홈 화면 추가)

---

## 작업 순서

1. `npm create vite` 로 프로젝트 생성, 템플릿 기본 파일 정리 (로고, 샘플 CSS 제거)
2. `useLocalStorage` 훅 작성 — 새로고침해도 데이터가 남는지부터 확인
3. 등록 폼 + 목록 렌더링 (일단 스타일 없이 동작부터)
4. 검색 필터링 → 복사 버튼 → 삭제 버튼
5. CSS 정리 (모바일 우선 레이아웃)
6. git 저장소 초기화 → GitHub 푸시 → Vercel 배포