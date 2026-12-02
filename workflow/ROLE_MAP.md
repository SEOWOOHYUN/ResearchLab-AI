# 역할 매핑

동일 역할 프롬프트를 두 팀이 공유한다. Team A/B는 연구단이고 Reviewer A/B/C는 팀 내부 Reviewer 1/2/3이다. 팀별 철학은 역할 교대에도 유지한다.

| 역할 | 프롬프트 | 팀 철학 |
|---|---|---|
| Reviewer 1 · 엄격 | [01](../prompts/01_REVIEWER_A.md) | A/B |
| Reviewer 2 · 중도 | [02](../prompts/02_REVIEWER_B.md) | A/B |
| Reviewer 3 · 비교적 관대 | [03](../prompts/03_REVIEWER_C.md) | A/B |
| Editor | [04](../prompts/04_EDITOR.md) | A/B |
| PI | [05](../prompts/05_PI.md) | A/B |
| PhD | [06](../prompts/06_PHD.md) | A/B |
| MS | [07](../prompts/07_MS.md) | A/B |
| Verifier | [08](../prompts/08_VERIFIER.md) | Neutral |
| Cross Examiner | [09](../prompts/09_CROSS_EXAMINER.md) | A/B |
| Debate | [10](../prompts/10_DEBATE.md) | A/B |
| Synthesis | [11](../prompts/11_SYNTHESIS.md) | Neutral |
| Intake | [12](../prompts/12_INTAKE.md) | Neutral |
| Journal | [13](../prompts/13_JOURNAL.md) | Neutral |
| Material Assessor (필요시) | [14](../prompts/14_MATERIAL_ASSESSOR.md) | Neutral |
| Benchmark Selector | [15](../prompts/15_BENCHMARK_SELECT.md) | Neutral |
| Blind Preparation | [16](../prompts/16_BLIND_PREP.md) | Neutral |
| Fresh Blind Reviewer | [17](../prompts/17_BLIND_REVIEWER.md) | Neutral |
| Blind Calibration | [18](../prompts/18_BLIND_CALIBRATE.md) | Neutral |

항상 [공통 규칙](../prompts/00_GLOBAL_RULES.md)을 먼저 제공한다. 이후 [A](../teams/BERRY.md), [B](../teams/ANDERSON.md) 또는 [Neutral](../teams/NEUTRAL.md), 해당 역할 프롬프트를 제공한다. 사용자가 제공한 자료 및 실행 식별 정보를 마지막에 붙인다. 팀 철학, 역할 선호와 공통 규칙이 충돌하면 공통 규칙과 증거 기준이 우선한다. 동일 팀의 역할도 개별 문맥에서 수행한다.

평가 전용 역할은 [제한 입력 규칙](../coordinator/REFERENCE_AND_BLIND.md)을 우선 적용한다. 일반 역할 입력을 자동 상속하지 않는다. Material Assessor는 추가 자료 영향 판정에만 조건부 생성한다.
