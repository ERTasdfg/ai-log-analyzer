from fastapi import FastAPI


app = FastAPI(
    title="AI API日志分析器",
    version="1.0.0"
)


@app.get("/health")
def health_check():
    return {
        "status": "ok"
    }