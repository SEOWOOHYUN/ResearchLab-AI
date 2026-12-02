# ResearchLab-AI v0.6.1

Berry × Anderson · ChatGPT Work / Dot 연구 행정 및 교차 검증 프레임워크.

사용자는 논문 및 보충 자료와 목표 게재지(저널 또는 학회/트랙)를 지정한다. Work 또는 Dot이 실제 하위 작업을 생성하고 진행 관리, 자료 전달, 승인 요청 및 결과 취합을 담당한다. 학술 판단은 별도의 연구 역할에 위임한다. 별도 API 키, 유료 API 호출, 추가 결제, 단일 채팅 역할 모의 수행은 기본 운영에서 허용하지 않는다.

## 실행

[START.md](START.md)의 요청을 복사해 Work 또는 Dot에 입력하고 논문을 첨부한다. 게재지는 사용자 입력값이며 PRB로 고정되지 않는다. 실행 환경은 Work 또는 Dot만 허용한다. 둘 다 사용할 수 없거나 독립 위임을 확인할 수 없으면 BLOCKED로 종료한다. 실제 기능 점검을 통과하기 전 비공개 원고를 하위 작업으로 전달하지 않는다.

| 연구단 | 철학 | 논리 / 가치 / 적합성 |
|---|---|---|
| A · Berry | 수학적 구조, 기하학, 불변량, 이론적 관계 | 50/35/15 |
| B · Anderson | 본질적 자유도, 물리적 메커니즘, 창발성, 검증 | 35/50/15 |
| Neutral | 독립 검증, 증거 중심 종합 | 공통 비교 40/35/25 |

가상의 연구 조직이며 실제 인물의 견해나 기관을 대표하지 않는다. 배점은 시스템 설정으로 학술지의 공식 배점이 아니다.

## 실행 구조

1. 기능 점검 및 승인 → 목표 게재지 조사와 Charter 초안 → 사용자 승인 C0.
2. 동일한 M0/C0와 Journal Profile을 사용해 각 팀 리뷰어 3명씩 총 6개 독립 리뷰를 실행한다.
3. 각 팀 에디터가 자기 팀 리뷰만 종합한다. 두 에디터의 결과가 동결되면 A 리뷰는 B 연구팀, B 리뷰는 A 연구팀에 전달한다.
4. PI → 사전 검증 → PhD → MS → PhD 검토 → PI 수정 후보 → 사후 검증을 양 트랙에서 수행한다.
5. 양 후보 동결 → 교차 검증 → 최대 2회 양방향 토론 → 중립 종합 M2 → 양팀 M2 검토 → 독립 최종 검증 → 사용자 승인.

## 문서

[공통 조정 규칙](coordinator/COMMON_RULES.md) · [기능 점검](coordinator/PREFLIGHT.md) · [Work](coordinator/WORK_INSTRUCTIONS.md) · [Dot](coordinator/DOT_INSTRUCTIONS.md) · [자료 전달](coordinator/ROUTING_RULES.md) · [승인](coordinator/APPROVAL_RULES.md) · [상태 관리](coordinator/STATE_MANAGEMENT.md) · [단계 정의](coordinator/stages.json)

[공통 연구 규칙](prompts/00_GLOBAL_RULES.md) · [Berry](teams/BERRY.md) · [Anderson](teams/ANDERSON.md) · [Neutral](teams/NEUTRAL.md) · [역할 매핑](workflow/ROLE_MAP.md) · [전체 흐름](workflow/WORKFLOW.md) · [게재지 조사](templates/JOURNAL_PROFILE.md) · [검증 기록](workflow/CAPABILITY_TEST.md)

## 한계

이 저장소는 Work/Dot의 실제 기능을 사용하는 지침 및 상태 정의이다. 자체 서비스나 API 실행기를 제공하지 않는다. 사용자 보고상 Work에서 두 독립 하위 에이전트의 병렬 실행, 결과 수집, 후속 위임이 성공했다. 모델 및 추론 수준, 전체 워크플로, 실제 파일 격리, Dot 실행은 검증되지 않았다. 매 실행마다 확인한다. 모델 지정이 불가능하면 실제 확인 가능한 설정을 보고하고 사용자가 승인하기 전 진행하지 않는다. 문맥을 분리해도 동일 모델의 오류 상관성을 제거할 수 없다. 의미 보존 및 승인 게이트는 플랫폼 권한으로 완전히 강제되지 않으므로 원고를 자동 덮어쓰지 않는다. 게재 가능성은 모의 판단이며 확률로 단정하지 않는다.

공개 저장소에 원고, 비공개 심사, 연구 산출물, 개인정보, 자격증명을 저장하지 않는다. AI 처리 권한 및 게재지 정책을 확인한다. 라이선스는 소유자가 별도로 결정한다.

## v0.6.1 승인 전달 수정

사용자 승인 원문과 작업별 자료 처리 허용 범위를 최초 하위 작업 요청에 포함한다. [위임 승인 전달 규칙](coordinator/DELEGATION_AUTHORIZATION.md)을 따른다. 상위 대화 상속 금지와 승인 전달은 별개이다. 2026-12-02 사용자 보고에서 파일 접근 전 승인이 확인되지 않아 중단된 사례를 반영한 변경이며, 수정 후 실제 실행은 아직 검증되지 않았다. 플랫폼 자체 승인 및 접근 제한은 우회하지 않는다.
