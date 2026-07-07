---
name: unit_test
description: Run pytest for tests targeting database.py in day2/01_rules_custom_instruction and report results
invokable: true
---

# 스킬: database.py 단위 테스트 실행 (day2/01_rules_custom_instruction 전용)

요약
- 이 스킬은 `day2/01_rules_custom_instruction/database.py`에 대응하는 단위 테스트만 실행하도록 범위를 좁힙니다. 해당 파일 관련 테스트(예: `tests/test_database.py` 또는 `day2/01_rules_custom_instruction/test_database.py`)를 대상으로 pytest를 실행하고 결과와 로그를 수집·정리하여 반환합니다.

범위
- 리포지토리 내부(workspace-scoped): KG-AI-Literacy-Learning-materials 저장소의 `day2/01_rules_custom_instruction` 내에서 database.py에 해당하는 테스트만 실행합니다.

전제 조건
- 시스템에 Python 3.8+가 설치되어 있어야 합니다.
- pytest가 사용 가능한 환경(전역 또는 가상환경)에 있어야 합니다.
- 리포지토리 루트에서 `python -m pytest`로 테스트를 실행할 수 있어야 합니다.

입력 파라미터(선택)
- python_path (string, optional): 특정 파이썬 인터프리터 경로(e.g. .venv/bin/python). 기본값: `python`.
- install_reqs (bool, optional): `day2/01_rules_custom_instruction/requirements.txt`가 있으면 의존성 설치를 수행할지 여부. 기본값: false(사용자 확인 권장).
- test_file (string, optional): 실행할 테스트 파일 경로. 기본값: `day2/01_rules_custom_instruction/test_database.py`.
- rerun_verbose_on_fail (bool, optional): 실패 시 상세 출력을 위해 `-vv --maxfail=1`로 재실행할지 여부. 기본 true.

수행 단계 (Step-by-step)
1. (선택) 제공된 `python_path` 또는 기본 `python` 실행 파일을 사용합니다.
2. 대상 디렉토리에 `requirements.txt`가 존재하고 `install_reqs`가 true이면 사용자에게 설치 진행 동의를 요청하고, 허가 시 `python -m pip install -r day2/01_rules_custom_instruction/requirements.txt`를 실행합니다.
3. 우선순위로 `test_file`(기본: `day2/01_rules_custom_instruction/test_database.py`)의 존재를 확인합니다.
   - 해당 파일이 존재하면 `python -m pytest -q {test_file}`를 실행하여 종료 코드, stdout, stderr를 캡처합니다.
   - 존재하지 않으면 `python -m pytest -q day2/01_rules_custom_instruction -k database -q` 또는 `python -m pytest -q day2/01_rules_custom_instruction`(테스트 위치에 따라)로 시도하여 database 관련 테스트를 찾습니다.
4. 실행 결과의 종료 코드가 0이면 테스트 통과로 간주하고 통과/실패 수 등 요약 리포트를 생성합니다.
5. 종료 코드가 0이 아닌 경우(실패)와 `rerun_verbose_on_fail`이 true이면, `python -m pytest -vv --maxfail=1 {test_target}`로 재실행하여 첫 실패의 전체 트레이스백을 캡처합니다(여기서 `{test_target}`은 실제로 실행한 파일/명령).
6. 최종적으로 구조화된 리포트(요약, 실패 테스트 목록 및 트레이스백(간략), 권장 조치)를 반환합니다.

결정 지점 및 분기
- 지정된 `test_file`이 없고 database 관련 테스트를 찾지 못하면: "database.py 관련 테스트가 발견되지 않았습니다. 테스트 템플릿(test_database.py)을 생성할까요?" 라고 사용자에게 묻습니다.
- requirements.txt가 있으면: 설치를 진행할지 사용자에게 확인합니다.
- 특정 Python 인터프리터를 원하면 해당 경로를 입력받아 사용합니다.

품질 기준 / 완료 확인
- pytest 실행이 완료되고(정상 종료 또는 실패) 다음 정보를 포함한 구조화된 요약을 반환하면 성공으로 간주합니다:
  - 종료 코드
  - 총 실행/통과/실패/스킵 건수
  - 실패 테스트 목록(테스트 이름과 간단한 메시지)
  - 실패에 대해 요청 시 전체 트레이스백(재실행으로 획득)
  - 권장 조치(예: assertion 수정, 환경 문제, 의존성 설치 등)

예시 호출 문구
- "database.py 관련 단위 테스트를 실행해줘"
- "day2/01_rules_custom_instruction/test_database.py만 pytest로 실행해줘"
- "해당 폴더 테스트를 .venv/bin/python으로 실행해줘"

실행 가능한 명령 예
- (의존성 설치) `python -m pip install -r day2/01_rules_custom_instruction/requirements.txt`
- (기본: 특정 테스트 파일 실행) `python -m pytest -q day2/01_rules_custom_instruction/test_database.py`
- (대체: database 관련 테스트만 필터링) `python -m pytest -q day2/01_rules_custom_instruction -k database`
- (재실행 상세) `python -m pytest -vv --maxfail=1 day2/01_rules_custom_instruction/test_database.py`

모호할 때 사용자에게 물어볼 질문
- "day2/01_rules_custom_instruction/requirements.txt에서 테스트 의존성을 설치할까요? (yes/no)"
- "워크스페이스 Python을 사용할까요, 아니면 특정 인터프리터 경로를 제공하시겠어요?"
- "database.py 관련 테스트가 없으면 기본 템플릿을 생성해 드릴까요?"

개선 계획(Iteration plan)
1. database.py 전용 실행 및 요약 리포트 제공(현재 버전).
2. 커버리지 리포트(--cov) 옵션과 `--cov-fail-under` 임계값 추가.
3. 플래키 테스트 대응: 자동 재시도 전략 및 `-k` 필터 기능 추가.
4. CI 통합 제안 및 GitHub Actions 워크플로 템플릿 생성 기능 추가.

저장 위치
- 스킬 문서는 저장소의 `.github/SKILL.md` 위치에 복사/동기 가능(관리자/운영 정책에 따름).

다음 단계
- 지금 테스트를 실행하려면 다음 중 선택하세요:
  1) 의존성 설치: yes/no
  2) 특정 Python 경로 사용: (경로 입력 또는 기본 사용)
  3) 기본 `python`으로 실행

--

(참고) 이 스킬은 `day2/01_rules_custom_instruction/database.py`에 관련된 테스트만 실행하도록 범위를 제한한 것입니다. 실제 실행 권한 또는 시스템 환경은 사용자 제공 인터프리터/쉘에 의존합니다.