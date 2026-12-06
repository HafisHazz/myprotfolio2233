from pathlib import Path

from fastapi import FastAPI, Query
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from data import PORTFOLIO_DATA
from models import (
    ExperienceItem,
    HealthResponse,
    PortfolioResponse,
    ProjectItem,
    SkillItem,
)

app = FastAPI(
    title="Hafis Mohamed Portfolio API",
    version="1.0.0",
    description="Python FastAPI backend serving portfolio data for the React frontend.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173",
        "http://localhost:4173",
        "http://127.0.0.1:4173",
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/api/health", response_model=HealthResponse)
def health_check() -> HealthResponse:
    """Return service health status."""
    return HealthResponse(status="ok", service="hafis-portfolio-api")


@app.get("/api/portfolio", response_model=PortfolioResponse)
def get_portfolio() -> PortfolioResponse:
    """Return the complete portfolio payload."""
    return PORTFOLIO_DATA


@app.get("/api/skills", response_model=list[SkillItem])
def get_skills() -> list[SkillItem]:
    """Return detailed skill categories."""
    return PORTFOLIO_DATA.skills


@app.get("/api/experience", response_model=list[ExperienceItem])
def get_experience() -> list[ExperienceItem]:
    """Return professional experience entries."""
    return PORTFOLIO_DATA.experience


@app.get("/api/projects", response_model=list[ProjectItem])
def get_projects(
    tag: str | None = Query(default=None, description="Optional tag filter"),
) -> list[ProjectItem]:
    """Return portfolio projects, optionally filtered by tag."""
    if not tag:
        return PORTFOLIO_DATA.projects
    needle = tag.strip().lower()
    return [
        project
        for project in PORTFOLIO_DATA.projects
        if any(needle in t.lower() for t in project.tags)
        or needle in project.category.lower()
    ]


FRONTEND_DIST = Path(__file__).resolve().parent.parent / "frontend" / "dist"
if FRONTEND_DIST.exists():
    assets_dir = FRONTEND_DIST / "assets"
    if assets_dir.exists():
        app.mount("/assets", StaticFiles(directory=assets_dir), name="assets")

    @app.get("/{full_path:path}")
    def serve_react_spa(full_path: str) -> FileResponse:
        """Serve the built React SPA when frontend/dist exists."""
        candidate = FRONTEND_DIST / full_path
        if full_path and candidate.is_file():
            return FileResponse(candidate)
        return FileResponse(FRONTEND_DIST / "index.html")
