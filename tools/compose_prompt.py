#!/usr/bin/env python3
"""Compose local Markdown role prompts. No network or API calls."""
from argparse import ArgumentParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TEAMS = {"A": "BERRY", "B": "ANDERSON", "neutral": "NEUTRAL"}
ROLES = {
    "reviewer1": "01_REVIEWER_A", "reviewer2": "02_REVIEWER_B",
    "reviewer3": "03_REVIEWER_C", "editor": "04_EDITOR", "pi": "05_PI",
    "phd": "06_PHD", "ms": "07_MS", "verifier": "08_VERIFIER",
    "cross": "09_CROSS_EXAMINER", "debate": "10_DEBATE", "synthesis": "11_SYNTHESIS",
    "intake": "12_INTAKE", "journal": "13_JOURNAL",
    "material_assessor": "14_MATERIAL_ASSESSOR", "benchmark_select": "15_BENCHMARK_SELECT",
    "blind_prep": "16_BLIND_PREP", "blind_reviewer": "17_BLIND_REVIEWER",
    "blind_calibrate": "18_BLIND_CALIBRATE",
}
NEUTRAL = {"verifier", "synthesis", "intake", "journal", "material_assessor", "benchmark_select", "blind_prep", "blind_reviewer", "blind_calibrate"}

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--team", required=True, choices=TEAMS)
    parser.add_argument("--role", required=True, choices=ROLES)
    args = parser.parse_args()
    if (args.team == "neutral") != (args.role in NEUTRAL):
        parser.error("neutral roles require neutral; team roles require A or B")
    paths = [ROOT / "prompts/00_GLOBAL_RULES.md",
             ROOT / "teams" / (TEAMS[args.team] + ".md"),
             ROOT / "prompts" / (ROLES[args.role] + ".md")]
    print("\n\n---\n\n".join(p.read_text(encoding="utf-8").strip() for p in paths))
    if args.role in {"benchmark_select", "blind_prep", "blind_reviewer", "blind_calibrate"}:
        print("\n제한 입력: REFERENCE_AND_BLIND.md의 역할별 허용 입력만 제공. 일반 M0/C0 및 내부 기록 자동 전달 금지.")
        return
    print("\n\n## 실행 정보 (조정자가 기입)\nRun ID / Track / Round / 실제 모델:\n"
          f"Team: {args.team} / Role: {args.role}\n"
          "원고 버전 / 승인 Charter / Journal Profile:\n허용 입력 및 파일 목록:\n"
          "현재 단계와 출력 양식:\n")

if __name__ == "__main__":
    main()
