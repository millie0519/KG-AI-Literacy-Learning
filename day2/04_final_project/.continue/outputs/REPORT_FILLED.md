# 나만의 프로젝트 결과물 정리 — snippo

성명: 
소속/팀: 
작성일: 2026-07-07

---

## 1. 프로젝트 개요
- 프로젝트 이름: snippo
- 한 줄 소개: 브라우저 localStorage 기반 개인 스니펫 보관소 — 스니펫 등록/검색/복사/삭제
- 해결하려던 문제 / 선택 이유: 서버 없이 빠르고 간편하게 자주 쓰는 HTML/CSS/JS 마크업 패턴을 저장·검색·복사할 수 있는 개인용 스니펫 보관함이 필요했음

## 2. 기술 스택
- 사용 언어/프레임워크 및 도구: Vite + React, plain CSS
- 상태관리: React useState, 커스텀 훅 useLocalStorage로 localStorage 동기화
- AI 도구: 해당 없음

## 3. 워크스페이스 Rule
- 이름: 프로젝트 개발 가이드 (CONTRIBUTING.md)
- 핵심 규칙 요약: 프로젝트의 개발·스타일 가이드로, 앱 개요·폴더 구조·데이터 모델·useLocalStorage 훅 사용법·UI/스타일 지침(모바일 우선·보라 악센트)·접근성 권장사항·예외 처리 및 테스트 체크리스트·브랜치/커밋 규칙을 포함합니다.
- 적용 전/후 변화: 일관된 코드·스타일·데이터 모델을 보장하여 인수인계와 검증이 쉬워지고 버그 및 비호환성 위험을 줄입니다.

## 4. 전역(Global) Rule
- 이름: 해당 없음
- 내용: 해당 없음

## 5. invokable Prompt (사용 가능한 Prompt)
- Prompt 이름: project-result-report
- 사용 시점: 프로젝트 제출용 보고서(.docx / .md)를 만들거나, 사용자가 "프로젝트 결과물 정리", "실습 보고서 작성" 등으로 요청할 때 호출합니다. 워크스페이스의 `.continue/CONTRIBUTING.md`와 코드·대화 내용을 참고해 15개 항목(answers JSON)을 채우고, 동일 내용을 마크다운 요약으로 출력합니다.
- 실제 호출 예시:
  1) 명령(간단): `invoke project-result-report` 또는 채팅에서 "프로젝트 결과물 정리해줘"
  2) 내부 프롬프트(예시):
     "You are an assistant that prepares the KG '나만의 프로젝트 결과물 정리' report for the project. Produce two outputs: (A) JSON named `answers` containing the 15 required fields (name, team, date, project_name, one_liner, problem, stack, ai_tools, ws_rule_name, ws_rule_content, ws_rule_diff, global_rule_name, global_rule_content, prompt_name, prompt_when, prompt_example, result_rule, result_prompt, files_modified, time_spent, next_steps) and (B) a markdown summary matching the 6-section template. Fill fields using the workspace files and conversation; for missing items set "해당 없음". Save the JSON to `.continue/outputs/answers.json` and the markdown to `.continue/outputs/REPORT_FILLED.md`.

## 6. 실행 확인 결과
- Rule 적용 결과: 카테고리 탭 추가 및 카테고리 배지 적용 — UI에서 분류별 필터링 가능
- Prompt 호출 결과: 해당 없음

---

## 변경된 파일(요약)
- index.html
- package.json
- src/main.jsx
- src/App.jsx
- src/index.css
- src/hooks/useLocalStorage.js
- src/components/SnippetForm.jsx
- src/components/SearchBar.jsx
- src/components/SnippetList.jsx
- src/components/SnippetCard.jsx
- day2/04_final_project/plan.md
- day2/04_final_project/CONTRIBUTING.md (moved to .continue/CONTRIBUTING.md)
- .continue/skills/reporting.md

## 작업 소요시간(추정)
- 약 3시간

## 다음 단계(권장)
- README 작성 및 Vercel 배포 준비
- localStorage 예외 처리(쓰기 실패 시 토스트 알림 등) 추가
- clipboard API 실패 시 fallback 처리(자동 선택 복사 안내 등)
- 기존 스니펫에 category 기본값 일괄 적용(마이그레이션)

---

## 주의 / 비고
- 일부 항목(name, team, ai_tools, ws_rule_*, global_rule_*, prompt_*)는 사용자가 직접 입력해야 합니다. 현재 answers.json에 해당 항목들은 빈값 또는 "해당 없음"으로 표기되어 있으니, 제출 전 작성자명·소속·필요한 Rule/Prompt 정보를 채워주세요.

파일(answers.json) 위치: `.continue/outputs/answers.json` — 이 JSON을 기반으로 docx 템플릿을 채워 도큐먼트를 생성할 수 있습니다.

원하시면 지금 이 REPORT_FILLED.md를 기반으로 docx 생성 안내(스크립트 사용법) 또는 실제 제출용 ZIP 패키지(지침서, 소스, outputs 폴더 포함) 생성 안내를 제공해 드리겠습니다.
