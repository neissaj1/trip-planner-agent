from fastapi import FastAPI

app = FastAPI(title="Trip Planner Agent")


@app.get("/health")
def health():
    """Answer "are you running?" without touching the database."""
    return {"status": "ok"}
