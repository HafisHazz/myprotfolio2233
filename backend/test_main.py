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
    assert len(payload["skills"]) == 5
    assert len(payload["projects"]) == 3
    assert payload["contact"]["email"] == "hafispmh755@gmail.com"


def test_get_projects_filter() -> None:
    response = client.get("/api/projects", params={"tag": "dax"})
    assert response.status_code == 200
    projects = response.json()
    assert len(projects) == 1
    assert projects[0]["title"] == "UK Road Accident Analysis"


def test_serve_built_react_spa() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert '<div id="root"></div>' in response.text


def test_serve_profile_photo() -> None:
    response = client.get("/photo.webp")
    assert response.status_code == 200
    assert response.headers["content-type"].startswith("image/")
    assert len(response.content) > 1000


