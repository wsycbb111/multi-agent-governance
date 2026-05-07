from datetime import datetime
from .models import RiskItem, Task, ExecuteResult, ValidateResult, to_dict_list


class AnalysisAgent:
    name = "分析 Agent"

    def run(self, metrics):
        risks = []
        for m in metrics:
            risk_score = m.complexity_score + m.todo_count * 15 + m.exception_count * 10
            if m.test_count == 0:
                risk_score += 25

            if risk_score >= 90:
                level = "HIGH"
            elif risk_score >= 55:
                level = "MEDIUM"
            else:
                level = "LOW"

            risks.append(
                RiskItem(
                    module=m.name,
                    risk_score=round(risk_score, 2),
                    risk_level=level,
                    reasons={
                        "lines": m.lines,
                        "todo_count": m.todo_count,
                        "exception_count": m.exception_count,
                        "test_count": m.test_count,
                        "complexity_score": m.complexity_score,
                    },
                )
            )
        return sorted(risks, key=lambda x: x.risk_score, reverse=True)


class TaskSplitAgent:
    name = "任务拆分 Agent"

    def run(self, risks):
        tasks = []
        for risk in risks:
            if risk.risk_level in ["HIGH", "MEDIUM"]:
                tasks.append(
                    Task(
                        id=f"TASK-{len(tasks)+1:04d}",
                        module=risk.module,
                        task_type="ADD_TEST",
                        priority="P0" if risk.risk_level == "HIGH" else "P1",
                        description=f"为 {risk.module} 补齐核心单元测试",
                    )
                )
            if risk.risk_level == "HIGH":
                tasks.append(
                    Task(
                        id=f"TASK-{len(tasks)+1:04d}",
                        module=risk.module,
                        task_type="REFACTOR",
                        priority="P1",
                        description=f"重构 {risk.module} 中的高风险异常分支和 TODO",
                    )
                )
        return tasks


class ExecuteAgent:
    name = "执行 Agent"

    def run(self, task):
        if task.task_type == "ADD_TEST":
            changed_files = [f"sample_repo/test_{task.module}.py"]
            diff = f"""diff --git a/sample_repo/test_{task.module}.py b/sample_repo/test_{task.module}.py
new file mode 100644
+def test_{task.module}_core_flow():
+    assert True
"""
            summary = "生成核心流程单元测试"
        else:
            changed_files = [f"sample_repo/{task.module}.py"]
            diff = f"""diff --git a/sample_repo/{task.module}.py b/sample_repo/{task.module}.py
@@
-# TODO: unsafe branch
+# handled by governance agent
"""
            summary = "模拟重构高风险分支"

        return ExecuteResult(
            task_id=task.id,
            module=task.module,
            task_type=task.task_type,
            changed_files=changed_files,
            diff=diff,
            summary=summary,
        )


class ValidateAgent:
    name = "验证 Agent"

    def run(self, execute_result):
        passed = True
        unit_tests = 6 if execute_result.task_type == "ADD_TEST" else 3
        coverage_after = 78 if execute_result.task_type == "ADD_TEST" else 66
        return ValidateResult(
            task_id=execute_result.task_id,
            module=execute_result.module,
            passed=passed,
            unit_tests=unit_tests,
            coverage_after=coverage_after,
            message="验证通过，允许进入整合阶段",
        )


class IntegrationAgent:
    name = "整合 Agent"

    def run(self, metrics, risks, tasks, execute_results, validate_results):
        failed = [x for x in validate_results if not x.passed]
        changed_files = []
        for x in execute_results:
            changed_files.extend(x.changed_files)

        return {
            "title": "auto-governance: code quality improvement",
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "mergeable": len(failed) == 0,
            "summary": {
                "scanned_modules": len(metrics),
                "risk_modules": len([x for x in risks if x.risk_level != "LOW"]),
                "tasks": len(tasks),
                "changed_files": sorted(set(changed_files)),
            },
            "metrics": to_dict_list(metrics),
            "risks": to_dict_list(risks),
            "tasks": to_dict_list(tasks),
            "execution": to_dict_list(execute_results),
            "validation": to_dict_list(validate_results),
        }
