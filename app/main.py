from fastapi import FastAPI

app = FastAPI(title="Workflow-Engine")

@app.get("/health")

async def health_check() -> dict[str, str]:
    """
    Health check endpoint
    """
    return {"status": "ok"}

