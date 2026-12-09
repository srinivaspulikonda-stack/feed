from pathlib import Path
import sys

from fastapi import FastAPI, Query

BASE_DIR = Path(__file__).resolve().parent.parent

sys.path.insert(0, str(BASE_DIR))

from jobfeed.feed import load, search

app = FastAPI(
    title="Fresher Job Feed API",
    description="Find fresher-friendly job opportunities",
    version="1.0.0"
)

JOBS_FILE = BASE_DIR / "data" / "jobs.json"


@app.get("/")
def home():
    return {
        "message": "Welcome to Fresher Job Feed API",
        "status": "running"
    }


@app.get("/jobs")
def get_jobs(
    city: str | None = None,
    q: str | None = Query(default=None, description="Search by job title"),
    fresher_only: bool = True
):
    jobs = load(JOBS_FILE)

    results = search(
        jobs,
        city=city,
        role_contains=q,
        fresher_only=fresher_only
    )

    return {
        "total": len(results),
        "jobs": results
    }