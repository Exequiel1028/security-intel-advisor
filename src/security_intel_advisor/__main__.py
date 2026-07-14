"""Command-line interface."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from .engine import assess, render_markdown, validate


ROOT = Path(__file__).resolve().parents[2]


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def write_outputs(payload: dict, output_dir: Path) -> None:
    result = assess(payload)
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "security_assessment.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf-8"
    )
    (output_dir / "security_brief.md").write_text(render_markdown(result), encoding="utf-8")
    print(f"wrote {output_dir / 'security_assessment.json'}")
    print(f"wrote {output_dir / 'security_brief.md'}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Defensive security assessment toolkit")
    sub = parser.add_subparsers(dest="command", required=True)
    validate_parser = sub.add_parser("validate")
    validate_parser.add_argument("input", type=Path)
    assess_parser = sub.add_parser("assess")
    assess_parser.add_argument("input", type=Path)
    assess_parser.add_argument("--output-dir", type=Path, default=Path("examples"))
    sub.add_parser("demo")
    args = parser.parse_args()

    if args.command == "validate":
        validate(load(args.input))
        print("valid")
    elif args.command == "assess":
        write_outputs(load(args.input), args.output_dir)
    else:
        write_outputs(load(ROOT / "fixtures" / "sample_assessment.json"), ROOT / "examples")


if __name__ == "__main__":
    main()
