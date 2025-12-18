"""
Integration tests for API endpoints
"""
from src.app import app
import json


def test_health_check():
    client = app.test_client()
    resp = client.get("/api/health")
    assert resp.status_code == 200
    data = resp.get_json()
    assert data["status"] == "ok"


def test_registration_success():
    client = app.test_client()
    payload = {
        "username": "testuser",
        "email": "test@example.com",
        "birth_date": "1990-05-15"
    }
    resp = client.post("/api/register", data=json.dumps(payload), content_type="application/json")
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["success"] is True


def test_registration_with_safari_format():
    client = app.test_client()
    payload = {
        "username": "safariuser",
        "email": "safari@example.com",
        "birth_date": "05/15/1990"
    }
    resp = client.post("/api/register", data=json.dumps(payload), content_type="application/json")
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["success"] is True


def test_registration_with_firefox_format():
    client = app.test_client()
    payload = {
        "username": "firefoxuser",
        "email": "firefox@example.com",
        "birth_date": "15/05/1990"
    }
    resp = client.post("/api/register", data=json.dumps(payload), content_type="application/json")
    assert resp.status_code == 201
    data = resp.get_json()
    assert data["success"] is True