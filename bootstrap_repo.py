from pathlib import Path

FILES = {
    "README.md": """# LeetCode Patterns — Greedy (Python)

Este repo es un playbook de patrones, no un dump de soluciones.

## Cómo correr
python run_all_tests.py
""",
    "run_all_tests.py": """from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    test_files = sorted(repo_root.glob("greedy/**/tests.py"))

    if not test_files:
        print("No test files found under greedy/**/tests.py")
        return 1

    print(f"Found {len(test_files)} test files.\\n")

    failed = 0
    for tf in test_files:
        rel = tf.relative_to(repo_root)
        print(f"=== Running {rel} ===")
        result = subprocess.run([sys.executable, str(tf)], cwd=repo_root)

        if result.returncode != 0:
            print(f"❌ FAILED: {rel}\\n")
            failed += 1
        else:
            print(f"✅ OK: {rel}\\n")

    if failed:
        print(f"Summary: {failed}/{len(test_files)} test files failed.")
        return 1

    print(f"Summary: All {len(test_files)} test files passed ✅")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
""",
    "greedy/00-greedy-playbook.md": """# Greedy Playbook (Python)

Patrones:
- Interval scheduling (ordenar por fin)
- Farthest reach (Jump Game)
- Resource management (cambio)
""",
    "greedy/_template/README.md": """# [Problem Name] (LeetCode #)

## Idea

## Greedy choice

## Proof sketch

## Complexity

## Pitfalls
""",
    "greedy/_template/solution.py": """def solve():
    raise NotImplementedError
""",
    "greedy/_template/tests.py": """from solution import solve

def test_basic():
    pass

if __name__ == "__main__":
    test_basic()
    print("OK")
""",
    "greedy/01-non-overlapping-intervals/README.md": """# Non-overlapping Intervals (LeetCode 435)

Greedy: ordenar por end y quedarte con el que termina antes.
""",
    "greedy/01-non-overlapping-intervals/solution.py": """from typing import List

def erase_overlap_intervals(intervals: List[List[int]]) -> int:
    if not intervals:
        return 0
    intervals.sort(key=lambda x: x[1])
    removals = 0
    current_end = intervals[0][1]
    for start, end in intervals[1:]:
        if start < current_end:
            removals += 1
        else:
            current_end = end
    return removals
""",
    "greedy/01-non-overlapping-intervals/tests.py": """from solution import erase_overlap_intervals

def test_examples():
    assert erase_overlap_intervals([[1,2],[2,3],[3,4],[1,3]]) == 1
    assert erase_overlap_intervals([[1,2],[1,2],[1,2]]) == 2
    assert erase_overlap_intervals([[1,2],[2,3]]) == 0

if __name__ == "__main__":
    test_examples()
    print("OK")
""",
    "greedy/02-jump-game/README.md": """# Jump Game (LeetCode 55)

Greedy: mantener max_reach.
""",
    "greedy/02-jump-game/solution.py": """from typing import List

def can_jump(nums: List[int]) -> bool:
    max_reach = 0
    for i, step in enumerate(nums):
        if i > max_reach:
            return False
        max_reach = max(max_reach, i + step)
        if max_reach >= len(nums) - 1:
            return True
    return True
""",
    "greedy/02-jump-game/tests.py": """from solution import can_jump

def test_examples():
    assert can_jump([2,3,1,1,4]) is True
    assert can_jump([3,2,1,0,4]) is False

if __name__ == "__main__":
    test_examples()
    print("OK")
""",
    "greedy/03-lemonade-change/README.md": """# Lemonade Change (LeetCode 860)

Greedy: para 20, dar 10+5 si se puede, si no 5+5+5.
""",
    "greedy/03-lemonade-change/solution.py": """from typing import List

def lemonade_change(bills: List[int]) -> bool:
    fives = 0
    tens = 0
    for b in bills:
        if b == 5:
            fives += 1
        elif b == 10:
            if fives == 0:
                return False
            fives -= 1
            tens += 1
        else:
            if tens > 0 and fives > 0:
                tens -= 1
                fives -= 1
            elif fives >= 3:
                fives -= 3
            else:
                return False
    return True
""",
    "greedy/03-lemonade-change/tests.py": """from solution import lemonade_change

def test_examples():
    assert lemonade_change([5,5,5,10,20]) is True
    assert lemonade_change([5,5,10,10,20]) is False

if __name__ == "__main__":
    test_examples()
    print("OK")
""",
}

def main():
    root = Path(".").resolve()
    for rel, content in FILES.items():
        path = root / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
    print(f"Created {len(FILES)} files.")

if __name__ == "__main__":
    main()

