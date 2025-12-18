#!/usr/bin/env python
"""Manual functional test for date format compatibility"""
import json
from src.app import app

def test_date_formats():
    """Test various date formats"""
    client = app.test_client()
    
    test_cases = [
        ("ISO format (YYYY-MM-DD)", "1990-05-15"),
        ("US format (MM/DD/YYYY)", "05/15/1990"),
        ("European format (DD/MM/YYYY)", "15/05/1990"),
        ("Invalid format", "invalid-date"),
        ("Future date", "2030-01-01"),
    ]
    
    print("=" * 60)
    print("Manual Functional Test - Date Format Compatibility")
    print("=" * 60)
    
    for name, date in test_cases:
        response = client.post(
            "/api/register",
            json={
                "username": "testuser",
                "email": "test@example.com",
                "birth_date": date
            }
        )
        result = json.loads(response.data)
        status = "✅ PASS" if response.status_code == 201 else "❌ FAIL"
        
        print(f"\n{name}: {date}")
        print(f"  Status Code: {response.status_code}")
        print(f"  Result: {status}")
        print(f"  Response: {result}")

if __name__ == "__main__":
    test_date_formats()
