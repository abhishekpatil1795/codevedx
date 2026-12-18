"""Run all three projects' tests with python run_tests.py from the repository root."""

import subprocess
import sys
from pathlib import Path


PROJECTS = (
    "project-1-student-management",
    "project-2-password-tool",
    "project-3-file-processing",
)


def main() -> int:
    root = Path(__file__).resolve().parent
    failed = []
    for project in PROJECTS:
        # Each project imports its own main.py, so isolate the module caches.
        print(f"Running {project}", flush=True)
        result = subprocess.run(
            [sys.executable, "-m", "unittest", "discover", "-v"],
            cwd=root / project,
            check=False,
        )
        if result.returncode:
            failed.append(project)
    if failed:
        print("Failed projects", *failed, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
