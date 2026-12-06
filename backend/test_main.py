from fastapi.testclient import TestClient

from main import app

client = TestClient(app)


def test_health_check() -> None:
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json() == {
        "status": "ok",
        "service": "hafis-portfolio-api",
    }


def test_get_portfolio() -> None:
    response = client.get("/api/portfolio")
    assert response.status_code == 200
    payload = response.json()
    assert payload["hero"]["greeting"] == "Hi, i'm hafis"
    assert len(payload["marquee_skills"]) == 21
    assert len(payload["skills"]) == 9
    assert len(payload["experience"]) == 1
    assert payload["experience"][0]["company"] == "Ucpro"
    assert len(payload["projects"]) == 7
    assert len(payload["education"]) == 1
    assert len(payload["certifications"]) == 2
    assert len(payload["achievements"]) == 3
    assert payload["contact"]["email"] == "hafispmh755@gmail.com"
    assert payload["contact"]["portfolio_handle"] == "Portfolio: hafismohamed725"


def test_get_experience() -> None:
    response = client.get("/api/experience")
    assert response.status_code == 200
    experience = response.json()
    assert len(experience) == 1
    assert experience[0]["role"] == "PHP Laravel Developer (Junior Developer)"
    assert len(experience[0]["highlights"]) == 8


def test_get_projects_filter() -> None:
    response = client.get("/api/projects", params={"tag": "rfm"})
    assert response.status_code == 200
    projects = response.json()
    assert len(projects) == 1
    assert projects[0]["title"] == "E-Commerce Customer Behavior Analysis"


def test_serve_built_react_spa() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert '<div id="root"></div>' in response.text


def test_serve_profile_photo() -> None:
    response = client.get("/photo.webp")
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("image/")
    assert len(response.content) > 1000
