# 상태 관리

비공개 작업 공간에 RUN_MANIFEST, STAGE_LEDGER, APPROVAL_LOG, M0, C0, Journal Profile, 보고서와 산출물을 버전별 저장한다. 작업 ID, 팀/역할, 입력/출력 파일, 모델/추론 수준(미확인 허용), 상태와 승인 ID를 기록한다. 파일 해시 또는 버전 식별자를 확인 가능한 경우 보존한다. 동결 파일을 덮어쓰지 않는다.

PENDING, RUNNING, FROZEN, NEEDS_APPROVAL, BLOCKED, FAILED를 사용한다. RUNNING은 실제 실행 확인 후, FROZEN은 실제 결과 회수와 형식 확인 후에만 기록한다. FROZEN은 과학적 PASS를 의미하지 않는다. 학술 상태와 실행 상태는 분리한다.

재개 시 현재 입력 버전, 승인, 실제 생성된 작업 및 동결 산출물을 확인한다. 중복 작업을 생성하지 않는다. 필요한 산출물 또는 안전한 상태 저장/이관이 없으면 BLOCKED. Work↔Dot 이동은 사용자가 환경을 선택하고 재점검한 경우에만 허용한다. 일반 채팅 모의 실행이나 사용자 수동 자료 전달 방식으로 전환하지 않는다.
