from fastapi import FastAPI
from pydantic import BaseModel, Field

from src.analyzer import analyze_logs


class LogEntry(BaseModel):
    request_id: str
    user: str
    model: str
    status: int
    tokens: int
    latency_ms: int


class AnalyzeRequest(BaseModel):
    logs: list[LogEntry]
    slow_threshold: int = Field(
        default=800,
        ge=0
    )


app = FastAPI(
    title="AI API日志分析器",
    version="1.0.0"
)


@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }


@app.post("/analyze")
def analyze_api(request: AnalyzeRequest):
    logs = [
        log.model_dump()
        for log in request.logs
    ]

    return analyze_logs(
        logs,
        slow_threshold=request.slow_threshold
    )
