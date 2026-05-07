from pathlib import Path
from .models import ModuleMetric


class RepoScanner:
    def scan(self, repo_path: str):
        root = Path(repo_path)
        metrics = []

        for py_file in root.glob("*.py"):
            content = py_file.read_text(encoding="utf-8")
            lines = [x for x in content.splitlines() if x.strip()]
            todo_count = content.count("TODO")
            exception_count = content.count("raise Exception")
            branch_count = content.count("if ") + content.count("for ") + content.count("while ")
            test_file = root / f"test_{py_file.name}"
            test_count = 1 if test_file.exists() else 0
            complexity_score = len(lines) + branch_count * 5 + exception_count * 8 + todo_count * 10

            metrics.append(
                ModuleMetric(
                    name=py_file.stem,
                    file_path=str(py_file),
                    lines=len(lines),
                    todo_count=todo_count,
                    exception_count=exception_count,
                    test_count=test_count,
                    complexity_score=complexity_score,
                )
            )

        return metrics
