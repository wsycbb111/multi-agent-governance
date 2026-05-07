# Multi Agent Governance 

一个面向大型代码仓库的多 Agent 智能治理最小可运行项目。

项目目标不是完整实现企业级自治研发平台，而是验证核心链路：

- 仓库风险扫描
- 任务拆分
- Agent 执行
- 自动测试验证
- 自动生成 PR 报告

整个流程采用多 Agent 协作模式，模拟真实代码治理系统中的长链推理与任务流转。

------

# 项目结构

```bash
multi-agent-governance-mvp/
├── app/
│   ├── main.py
│   ├── agents/
│   │   ├── analysis_agent.py
│   │   ├── task_split_agent.py
│   │   ├── execute_agent.py
│   │   ├── validate_agent.py
│   │   └── integration_agent.py
│   ├── models/
│   │   └── schemas.py
│   └── services/
│       └── governance_pipeline.py
├── requirements.txt
└── README.md
```

------

# 功能

当前 MVP 已实现：

## 1. Analysis Agent

负责扫描仓库风险。

当前模拟：

- 代码复杂度
- 错误数量
- 测试覆盖率
- 模块依赖关系

输出：

```json
{
  "module": "payment-service",
  "risk_score": 93.4,
  "risk_level": "HIGH"
}
```

------

## 2. Task Split Agent

将高风险模块自动拆分为多个治理任务。

例如：

- BUG 修复
- 单测补齐
- 性能优化

输出任务：

```json
{
  "task_type": "BUG_FIX",
  "priority": "P0"
}
```

------

## 3. Execute Agent

模拟代码修改。

当前实现：

- 自动生成 fake diff
- 模拟代码修复
- 模拟缓存优化
- 模拟测试补齐

后续可以替换为：

- GPT-4.1
- Claude
- DeepSeek
- Qwen
- 本地 Code LLM

------

## 4. Validate Agent

执行验证流程。

当前模拟：

- 单元测试数量
- 集成测试数量
- 覆盖率提升
- 是否通过验证

未来可接入：

- pytest
- junit
- sonarQube
- Jacoco
- GitHub Actions

------

## 5. Integration Agent

负责整合多个 Agent 输出。

生成：

- PR 报告
- 影响分析
- 风险总结
- 是否允许合并

------

# 启动

## 安装依赖

```bash
pip install -r requirements.txt
```

------

## 启动服务

```bash
uvicorn app.main:app --reload
```

启动后访问：

```text
http://127.0.0.1:8000
```

------

# API

## 执行治理流程

### 请求

```http
POST /governance/run
```

------

### 返回示例

```json
{
  "summary": {
    "risk_modules": 3,
    "tasks": 5,
    "passed_tasks": 4,
    "failed_tasks": 1
  },
  "mergeable": false
}
```

------

# 技术栈

当前：

- Python 3.11+
- FastAPI
- Pydantic
- Uvicorn

------

# 后续扩展方向

## 真实 Git 仓库接入

可接入：

- GitHub API
- GitLab API
- Gitea
- Bitbucket

实现：

- 自动拉取 Commit
- 自动分析 PR
- 自动生成代码修改

------

## LLM Agent 化

当前 Agent 为规则模拟。

后续可替换为真实模型：

| Agent       | 推荐模型    |
| ----------- | ----------- |
| Analysis    | DeepSeek-R1 |
| Execute     | Claude Code |
| Validate    | GPT-4.1     |
| Integration | Gemini 2.5  |

------

## 长链推理

当前上下文为内存传递。

后续可升级：

- LangGraph
- AutoGen
- CrewAI
- OpenAI Agents SDK

实现：

- 长上下文共享
- Agent 状态恢复
- 任务回溯
- 多阶段推理

------

## 向量知识库

未来可加入：

- ChromaDB
- Milvus
- PGVector

用于：

- 历史修复检索
- 类似 BUG 推荐
- 技术债演化分析

------

# 示例链路

```text
Analysis Agent
    ↓
Task Split Agent
    ↓
Execute Agent
    ↓
Validate Agent
    ↓
Integration Agent
    ↓
生成 PR 报告
```

------

