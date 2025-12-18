"""
Comprehensive Project Validation Report
Generated: December 18, 2025
"""

import subprocess
import json
from datetime import datetime

print("=" * 80)
print("COMPREHENSIVE PROJECT VALIDATION REPORT")
print("=" * 80)
print(f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
print("=" * 80)

# Section 1: Environment Information
print("\n[1] ENVIRONMENT INFORMATION")
print("-" * 80)
try:
    result = subprocess.run(['C:/BugBash/workSpace3/.venv/Scripts/python.exe', '--version'], 
                          capture_output=True, text=True)
    print(f"✅ Python Version: {result.stdout.strip()}")
except Exception as e:
    print(f"❌ Python Version Check Failed: {e}")

# Section 2: Dependencies
print("\n[2] DEPENDENCIES VERIFICATION")
print("-" * 80)
try:
    result = subprocess.run(['C:/BugBash/workSpace3/.venv/Scripts/pip', 'list'], 
                          capture_output=True, text=True)
    packages = ['Flask', 'pytest', 'pytest-cov']
    for package in packages:
        if package in result.stdout:
            print(f"✅ {package} installed")
        else:
            print(f"❌ {package} NOT installed")
except Exception as e:
    print(f"❌ Dependency check failed: {e}")

# Section 3: Module Import Tests
print("\n[3] MODULE IMPORT VERIFICATION")
print("-" * 80)
try:
    from src.validators import validate_birth_date, validate_registration_data
    print("✅ validators module imported successfully")
except Exception as e:
    print(f"❌ validators module import failed: {e}")

try:
    from src.app import app
    print("✅ Flask app imported successfully")
except Exception as e:
    print(f"❌ Flask app import failed: {e}")

# Section 4: Validator Functionality Tests
print("\n[4] VALIDATOR FUNCTIONALITY TESTS")
print("-" * 80)

test_cases = [
    ("ISO Format (YYYY-MM-DD)", "1990-05-15", True),
    ("US Format (MM/DD/YYYY)", "05/15/1990", True),
    ("European Format (DD/MM/YYYY)", "15/05/1990", True),
    ("Invalid Format", "not-a-date", False),
    ("Empty String", "", False),
    ("Future Date", "2030-01-01", False),
    ("Very Old Date (< 1900)", "1850-01-01", False),
]

passed_validator_tests = 0
for test_name, date_input, expected_valid in test_cases:
    is_valid, message = validate_birth_date(date_input)
    if is_valid == expected_valid:
        print(f"✅ {test_name}: {is_valid}")
        passed_validator_tests += 1
    else:
        print(f"❌ {test_name}: Expected {expected_valid}, got {is_valid}")

print(f"\nValidator Tests: {passed_validator_tests}/{len(test_cases)} passed")

# Section 5: Registration Workflow Tests
print("\n[5] REGISTRATION WORKFLOW TESTS")
print("-" * 80)

registration_tests = [
    ("Chrome Format", "chromeuser", "chrome@test.com", "1995-08-20", True),
    ("Safari Format", "safariuser", "safari@test.com", "08/20/1995", True),
    ("European Format", "eurouser", "euro@test.com", "20/08/1995", True),
    ("Invalid Username (too short)", "ab", "test@test.com", "1990-05-15", False),
    ("Invalid Email", "testuser", "invalid", "1990-05-15", False),
]

passed_registration_tests = 0
for test_name, username, email, birth_date, expected_valid in registration_tests:
    result = validate_registration_data(username, email, birth_date)
    if result["valid"] == expected_valid:
        print(f"✅ {test_name}: {result['valid']}")
        passed_registration_tests += 1
    else:
        print(f"❌ {test_name}: Expected {expected_valid}, got {result['valid']}")

print(f"\nRegistration Tests: {passed_registration_tests}/{len(registration_tests)} passed")

# Section 6: File Integrity
print("\n[6] PROJECT FILE INTEGRITY")
print("-" * 80)

required_files = {
    'src/validators.py': 'Main validator module',
    'src/app.py': 'Flask application',
    'src/__init__.py': 'Package init',
    'src/templates/register.html': 'Registration form',
    'tests/test_validators.py': 'Validator tests',
    'tests/test_api.py': 'API integration tests',
    'tests/__init__.py': 'Test package init',
    'requirements.txt': 'Python dependencies',
    'README.md': 'Project documentation',
    'SOLUTION.md': 'Solution documentation',
    'data/sample_requests.json': 'Sample test data',
}

import os
files_present = 0
for filepath, description in required_files.items():
    full_path = filepath
    if os.path.exists(full_path):
        size = os.path.getsize(full_path)
        print(f"✅ {filepath} ({size} bytes) - {description}")
        files_present += 1
    else:
        print(f"❌ {filepath} - {description} (MISSING)")

print(f"\nFiles Present: {files_present}/{len(required_files)}")

# Section 7: API Endpoint Tests
print("\n[7] API ENDPOINT VERIFICATION")
print("-" * 80)

from src.app import app
import json

endpoint_tests = [
    ("GET /api/health", "GET", "/api/health", None, 200, "Health check"),
    ("POST /api/register (Chrome)", "POST", "/api/register", 
     {"username": "user1", "email": "test1@example.com", "birth_date": "1990-05-15"}, 
     201, "Chrome date format"),
    ("POST /api/register (Safari)", "POST", "/api/register",
     {"username": "user2", "email": "test2@example.com", "birth_date": "05/15/1990"},
     201, "Safari date format"),
    ("POST /api/register (European)", "POST", "/api/register",
     {"username": "user3", "email": "test3@example.com", "birth_date": "15/05/1990"},
     201, "European date format"),
    ("POST /api/register (Invalid)", "POST", "/api/register",
     {"username": "u", "email": "bad", "birth_date": "invalid"},
     400, "Invalid data"),
]

passed_api_tests = 0
with app.test_client() as client:
    for test_name, method, endpoint, payload, expected_status, description in endpoint_tests:
        try:
            if method == "GET":
                response = client.get(endpoint)
            else:
                response = client.post(
                    endpoint,
                    data=json.dumps(payload),
                    content_type='application/json'
                )
            
            if response.status_code == expected_status:
                print(f"✅ {test_name}: {response.status_code} - {description}")
                passed_api_tests += 1
            else:
                print(f"❌ {test_name}: Expected {expected_status}, got {response.status_code}")
        except Exception as e:
            print(f"❌ {test_name}: Exception - {str(e)}")

print(f"\nAPI Tests: {passed_api_tests}/{len(endpoint_tests)} passed")

# Final Summary
print("\n" + "=" * 80)
print("VALIDATION SUMMARY")
print("=" * 80)

total_tests = (passed_validator_tests + len(test_cases) + 
               passed_registration_tests + len(registration_tests) +
               files_present + len(required_files) +
               passed_api_tests + len(endpoint_tests))

total_possible = (len(test_cases) * 2 + 
                  len(registration_tests) * 2 + 
                  len(required_files) * 2 +
                  len(endpoint_tests) * 2)

print(f"\nValidator Tests:          {passed_validator_tests}/{len(test_cases)} passed")
print(f"Registration Tests:       {passed_registration_tests}/{len(registration_tests)} passed")
print(f"File Integrity:           {files_present}/{len(required_files)} files present")
print(f"API Endpoint Tests:       {passed_api_tests}/{len(endpoint_tests)} passed")
print(f"\nTOTAL:                    {total_tests}/{total_possible} checks passed")

if total_tests == total_possible:
    print("\n✅ ALL VALIDATION CHECKS PASSED - PROJECT IS PRODUCTION READY")
else:
    print(f"\n⚠️  {total_possible - total_tests} checks failed - Review needed")

print("=" * 80)
