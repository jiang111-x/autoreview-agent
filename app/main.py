from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from datetime import datetime
import random

app = FastAPI(title="AutoReview Agent", version="0.1.0")

class ReviewRequest(BaseModel):
    pr_number: int
    repository: str
    changed_files: list[str]

def run_agent_workflow(payload: ReviewRequest):
    findings = [
        {
            "agent": "Security Scan Agent",
            "severity": "high",
            "file": "app/db.py",
            "line": 142,
            "title": "Potential SQL injection risk",
            "suggestion": "Use parameterized queries instead of string interpolation."
        },
        {
            "agent": "Architecture Review Agent",
            "severity": "medium",
            "file": "app/user_service.py",
            "line": 87,
            "title": "Service layer directly imports database adapter",
            "suggestion": "Move persistence access behind a repository interface."
        },
        {
            "agent": "Test Case Agent",
            "severity": "low",
            "file": "tests/test_user_service.py",
            "line": 1,
            "title": "Missing boundary tests for invalid user status",
            "suggestion": "Add tests for suspended, deleted, and expired users."
        },
    ]
    return {
        "pr_number": payload.pr_number,
        "repository": payload.repository,
        "status": "completed",
        "token_usage": random.randint(65000, 98000),
        "duration_seconds": random.randint(25, 55),
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "findings": findings,
    }

@app.get("/", response_class=HTMLResponse)
def dashboard():
    return """
    <html>
    <head>
        <title>AutoReview Agent</title>
        <style>
            body { background:#0f172a; color:#e5e7eb; font-family:Inter,Arial,sans-serif; padding:32px; }
            .grid { display:grid; grid-template-columns: repeat(5, 1fr); gap:16px; margin-bottom:24px; }
            .card { background:#111827; border:1px solid #243244; border-radius:16px; padding:18px; }
            .num { font-size:28px; font-weight:800; margin-top:8px; }
            .panel { background:#111827; border:1px solid #243244; border-radius:16px; padding:20px; }
            .log { color:#9ca3af; line-height:1.8; font-family:monospace; }
            .ok { color:#22c55e; } .warn { color:#f59e0b; } .bad { color:#ef4444; }
        </style>
    </head>
    <body>
        <h1>AutoReview Agent Dashboard</h1>
        <p>Multi-agent AI PR review workflow · demo environment</p>
        <div class="grid">
            <div class="card">PRs Today<div class="num">42</div></div>
            <div class="card">Avg Runtime<div class="num">38s</div></div>
            <div class="card">Tokens Today<div class="num">2.8M</div></div>
            <div class="card">Issues Found<div class="num">17</div></div>
            <div class="card">Success Rate<div class="num">96%</div></div>
        </div>
        <div class="panel">
            <h2>Latest Agent Run</h2>
            <div class="log">
                <div>[10:18:22] PR #248 detected from demo/api-service</div>
                <div>[10:18:23] <span class="ok">Diff Analyze Agent completed</span></div>
                <div>[10:18:31] <span class="warn">Security Scan Agent found 1 high-risk issue</span></div>
                <div>[10:18:38] Architecture Review Agent completed</div>
                <div>[10:18:43] Test Case Agent generated 3 suggestions</div>
                <div>[10:18:49] <span class="ok">Review Summary posted to GitHub</span></div>
            </div>
        </div>
    </body>
    </html>
    """

@app.post("/webhook/github")
async def github_webhook(payload: ReviewRequest):
    return run_agent_workflow(payload)
