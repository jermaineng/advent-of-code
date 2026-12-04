"""Run a day.

Usage:
    python run.py 3        # run the examples, then input.txt
    python run.py 3 -e     # examples only
    python run.py 3 -i     # real input only

Each day folder has:
    solution.py   defines part1(data) and/or part2(data)
    input.txt     your puzzle input
    examples.py   optional, the puzzle's examples and their answers:

    EXAMPLES = [
        ("example input", part1_answer, part2_answer),
    ]

Use None to skip a part for that example. Multi-line examples can be
triple-quoted strings; indentation and surrounding blank lines are stripped.
"""
import argparse
import importlib.util
import textwrap
import time
from pathlib import Path
from types import ModuleType

YEAR_DIR = Path(__file__).parent


def load_module(path: Path) -> ModuleType:
    spec = importlib.util.spec_from_file_location(path.stem, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def check(answer: object, expected: object) -> str:
    if expected is None:
        return ""
    return "  (correct)" if answer == expected else f"  (WRONG, expected {expected})"


def run(solution: ModuleType, label: str, data: str, expected: list | None = None) -> None:
    """Run each part on data. For examples (expected given), only run parts that have an answer."""
    print(f"[{label}]")
    for name, want in zip(("part1", "part2"), expected or (None, None)):
        solve = getattr(solution, name, None)
        if solve is None or (expected is not None and want is None):
            continue
        start = time.perf_counter()
        answer = solve(data)
        ms = (time.perf_counter() - start) * 1000
        print(f"  {name}: {answer}  ({ms:.1f} ms){check(answer, want)}")
    print()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("day", type=int)
    which = parser.add_mutually_exclusive_group()
    which.add_argument("-e", "--example", action="store_true", help="run examples only")
    which.add_argument("-i", "--input", action="store_true", help="run input.txt only")
    args = parser.parse_args()

    day_dir = YEAR_DIR / f"day-{args.day:02d}"
    solution_path = day_dir / "solution.py"
    if not solution_path.exists():
        parser.error(f"{solution_path.relative_to(YEAR_DIR)} not found")

    solution = load_module(solution_path)
    examples_path = day_dir / "examples.py"
    examples = load_module(examples_path).EXAMPLES if examples_path.exists() else []
    if not args.input:
        for i, (data, *expected) in enumerate(examples, start=1):
            run(solution, f"example {i}", textwrap.dedent(data).strip("\n"), expected)
    if not args.example:
        input_path = day_dir / "input.txt"
        data = input_path.read_text().strip("\n") if input_path.exists() else ""
        if data:
            run(solution, "input", data)
        else:
            print("[input] input.txt missing or empty, skipping")


if __name__ == "__main__":
    main()
