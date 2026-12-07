from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def register(email="a@b.com", password="password123"):
    return client.post(
        "/auth/register", json={"email": email, "password": password}
    )


def test_register_and_duplicate():
    assert register().status_code == 201
    assert register().status_code == 409


def test_login_and_me():
    register()
    r = client.post(
        "/auth/login", data={"username": "a@b.com", "password": "password123"}
    )
    assert r.status_code == 200
    token = r.json()["access_token"]
    me = client.get("/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert me.json()["email"] == "a@b.com"


def test_wrong_password():
    register()
    r = client.post(
        "/auth/login", data={"username": "a@b.com", "password": "wrong-pass"}
    )
    assert r.status_code == 401
