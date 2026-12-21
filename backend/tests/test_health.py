from app import create_app


def test_health_endpoint():
    app = create_app()
    app.config["TESTING"] = True
    response = app.test_client().get("/api/v1/health")

    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"
