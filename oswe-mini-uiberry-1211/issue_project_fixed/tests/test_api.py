"""
Integration tests for API endpoints
"""
import json
from src.app import app


def test_health_endpoint():
    client = app.test_client()
    res = client.get('/api/health')
    assert res.status_code == 200
    data = json.loads(res.data)
    assert data['status'] == 'ok'


def test_register_success_with_iso_date():
    client = app.test_client()
    payload = {
        "username": "testuser",
        "email": "test@example.com",
        "birth_date": "1990-05-15"
    }
    res = client.post('/api/register', json=payload)
    assert res.status_code == 201
    data = json.loads(res.data)
    assert data['success'] is True


def test_register_success_with_us_date():
    client = app.test_client()
    payload = {
        "username": "safariuser",
        "email": "safari@example.com",
        "birth_date": "05/15/1990"
    }
    res = client.post('/api/register', json=payload)
    assert res.status_code == 201
    data = json.loads(res.data)
    assert data['success'] is True


def test_register_success_with_eu_date():
    client = app.test_client()
    payload = {
        "username": "firefoxuser",
        "email": "firefox@example.com",
        "birth_date": "15/05/1990"
    }
    res = client.post('/api/register', json=payload)
    assert res.status_code == 201
    data = json.loads(res.data)
    assert data['success'] is True


def test_register_invalid_data_structure():
    client = app.test_client()
    res = client.post('/api/register', data="not-json", content_type='application/json')
    assert res.status_code == 400
    data = json.loads(res.data)
    assert data['success'] is False
