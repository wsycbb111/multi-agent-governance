from dataclasses import dataclass, asdict
from typing import List, Dict, Any


@dataclass
class ModuleMetric:
    name: str
    file_path: str
    lines: int
    todo_count: int
    exception_count: int
    test_count: int
    complexity_score: int


@dataclass
class RiskItem:
    module: str
    risk_score: float
    risk_level: str
    reasons: Dict[str, Any]


@dataclass
class Task:
    id: str
    module: str
    task_type: str
    priority: str
    description: str


@dataclass
class ExecuteResult:
    task_id: str
    module: str
    task_type: str
    changed_files: List[str]
    diff: str
    summary: str


@dataclass
class ValidateResult:
    task_id: str
    module: str
    passed: bool
    unit_tests: int
    coverage_after: int
    message: str


def to_dict_list(items):
    return [asdict(x) for x in items]
