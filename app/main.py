from fastapi import FastAPI

from app.routers import workflows

app = FastAPI(title="Workflow-Engine")
app.include_router(workflows.router)

@app.get("/health")

async def health_check() -> dict[str, str]:
    """
    Health check endpoint
    """
    return {"status": "ok"}

