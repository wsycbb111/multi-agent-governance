from pathlib import Path
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request

from .repo_scanner import RepoScanner
from .agents import AnalysisAgent, TaskSplitAgent, ExecuteAgent, ValidateAgent, IntegrationAgent

app = FastAPI(title="Multi Agent Code Governance MVP")
templates = Jinja2Templates(directory=str(Path(__file__).parent / "templates"))

BASE_DIR = Path(__file__).resolve().parents[1]
DEFAULT_REPO = BASE_DIR / "sample_repo"


def run_governance(repo_path: str):
    scanner = RepoScanner()
    analysis_agent = AnalysisAgent()
    task_split_agent = TaskSplitAgent()
    execute_agent = ExecuteAgent()
    validate_agent = ValidateAgent()
    integration_agent = IntegrationAgent()

    metrics = scanner.scan(repo_path)
    risks = analysis_agent.run(metrics)
    tasks = task_split_agent.run(risks)

    execute_results = []
    validate_results = []

    for task in tasks:
        execute_result = execute_agent.run(task)
        validate_result = validate_agent.run(execute_result)
        execute_results.append(execute_result)
        validate_results.append(validate_result)

    return integration_agent.run(metrics, risks, tasks, execute_results, validate_results)


@app.get("/", response_class=HTMLResponse)
def index(request: Request):
    result = run_governance(str(DEFAULT_REPO))
    return templates.TemplateResponse("index.html", {
        "request": request,
        "repo_path": str(DEFAULT_REPO),
        "result": result,
    })


@app.post("/run", response_class=HTMLResponse)
def run(request: Request, repo_path: str = Form(...)):
    result = run_governance(repo_path)
    return templates.TemplateResponse("index.html", {
        "request": request,
        "repo_path": repo_path,
        "result": result,
    })


@app.get("/api/run")
def api_run(repo_path: str = str(DEFAULT_REPO)):
    return JSONResponse(run_governance(repo_path))
