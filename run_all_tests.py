from __future__ import annotations

import subprocess
import sys
from pathlib import Path


def main() -> int:
    repo_root = Path(__file__).resolve().parent
    test_files = sorted(repo_root.glob("greedy/**/tests.py"))

    if not test_files:
        print("No test files found under greedy/**/tests.py")
        return 1

    print(f"Found {len(test_files)} test files.\n")

    failed = 0
    for tf in test_files:
        rel = tf.relative_to(repo_root)
        print(f"=== Running {rel} ===")
        result = subprocess.run([sys.executable, str(tf)], cwd=repo_root)

        if result.returncode != 0:
            print(f"❌ FAILED: {rel}\n")
            failed += 1
        else:
            print(f"✅ OK: {rel}\n")

    if failed:
        print(f"Summary: {failed}/{len(test_files)} test files failed.")
        return 1

    print(f"Summary: All {len(test_files)} test files passed ✅")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
