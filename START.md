# START · Work 또는 Dot 실행 요청

ChatGPT에서 Work를 열거나 사용 가능한 Dot을 선택한다. 다음 요청을 붙여 넣고 논문/보충 자료를 첨부한다. 대괄호는 사용자가 입력한다. 목표 게재지는 필수이며 기본값을 임의 적용하지 않는다.

```text
ResearchLab-AI를 실행해줘.
Repository: https://github.com/SEOWOOHYUN/ResearchLab-AI
목표 게재지: [저널 또는 학회명 / 트랙·논문 유형]
실행 환경: [현재 Work 또는 Dot]
선호 모델: GPT-6.2 계열
연구 자료: 첨부한 원고 및 보충 자료

저장소 START.md, AGENTS.md, coordinator/COMMON_RULES.md, PREFLIGHT.md, 현재 환경 전용 지침, ROUTING_RULES.md, APPROVAL_RULES.md, STATE_MANAGEMENT.md 및 stages.json을 읽어. 실행할 때 해당 역할의 prompts/, teams/, templates/ 파일을 읽고 전달해.

실제 기능 점검 계획을 먼저 승인받아. 별도의 독립 하위 작업 2개를 실제 생성해 병렬 실행, 상위 문맥 상속 차단, 결과 수집과 후속 위임, 비공개 테스트 파일 전달을 검증해. 지원되지 않는 항목을 추측하지 마. 사용 모델과 추론 수준을 확인할 수 없다면 미확인으로 보고해. 결과와 자료 처리 범위를 승인받기 전 실제 원고를 전달하지 마.

목표 게재지의 공식 심사 기준과 최근 관련 논문을 별도 작업에서 조사하고, Research Charter 초안을 별도 작업에서 작성해. 두 문서를 승인받은 후 동일 M0/C0로 Berry와 Anderson을 독립 실행해. 역할 교대, 교차 검증, 토론, 중립 종합을 관리해. 너는 행정 담당자이며 연구 판단을 대신하지 마.

별도 API 호출, 추가 결제, 공개 업로드, 일반 채팅 역할 모의 수행은 금지해. Work/Dot만 허용하며 불가능하면 BLOCKED로 보고해. 핵심 논리 변경은 객관적 근거 및 명시적인 사용자 승인이 필요해. 최종 후보를 자동 확정하거나 원고를 덮어쓰지 마.
```

저장소의 공개 문서만 읽는다. 연구 자료를 공개 저장소에 올리지 않는다. 실행 시작 전 [기능 점검](coordinator/PREFLIGHT.md)을 따른다. 입력 누락 또는 게재지 동명이 있으면 사용자에게 확인한다.
