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
}
NEUTRAL = {"verifier", "synthesis", "intake", "journal"}

def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--team", required=True, choices=TEAMS)
    parser.add_argument("--role", required=True, choices=ROLES)
    args = parser.parse_args()
    if (args.team == "neutral") != (args.role in NEUTRAL):
        parser.error("verifier, synthesis, intake and journal require neutral; other roles require A or B")
    paths = [ROOT / "prompts/00_GLOBAL_RULES.md",
             ROOT / "teams" / (TEAMS[args.team] + ".md"),
             ROOT / "prompts" / (ROLES[args.role] + ".md")]
    print("\n\n---\n\n".join(p.read_text(encoding="utf-8").strip() for p in paths))
    print("\n\n## 실행 정보 (조정자가 기입)\nRun ID / Track / Round / 실제 모델:\n"
          f"Team: {args.team} / Role: {args.role}\n"
          "원고 버전 / 승인 Charter / Journal Profile:\n허용 입력 및 파일 목록:\n"
          "현재 단계와 출력 양식:\n")

if __name__ == "__main__":
    main()
