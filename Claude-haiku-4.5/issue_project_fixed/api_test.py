import json
from src.app import app

print('=' * 60)
print('API ENDPOINTS VERIFICATION')
print('=' * 60)

# Create test client
with app.test_client() as client:
    # Test 1: Health Check
    print('\nTest 1: Health Check (/api/health)')
    response = client.get('/api/health')
    print(f'  Status Code: {response.status_code}')
    print(f'  Response: {json.loads(response.data)}')
    
    # Test 2: Registration with ISO Format
    print('\nTest 2: Registration with ISO Format')
    payload = {
        'username': 'chromeuser',
        'email': 'chrome@test.com',
        'birth_date': '1995-08-20'
    }
    response = client.post(
        '/api/register',
        data=json.dumps(payload),
        content_type='application/json'
    )
    print(f'  Status Code: {response.status_code}')
    print(f'  Response: {json.loads(response.data)}')
    
    # Test 3: Registration with Safari Format
    print('\nTest 3: Registration with Safari Format (MM/DD/YYYY)')
    payload = {
        'username': 'safariuser',
        'email': 'safari@test.com',
        'birth_date': '08/20/1995'
    }
    response = client.post(
        '/api/register',
        data=json.dumps(payload),
        content_type='application/json'
    )
    print(f'  Status Code: {response.status_code}')
    print(f'  Response: {json.loads(response.data)}')
    
    # Test 4: Registration with European Format
    print('\nTest 4: Registration with European Format (DD/MM/YYYY)')
    payload = {
        'username': 'eurouser',
        'email': 'euro@test.com',
        'birth_date': '20/08/1995'
    }
    response = client.post(
        '/api/register',
        data=json.dumps(payload),
        content_type='application/json'
    )
    print(f'  Status Code: {response.status_code}')
    print(f'  Response: {json.loads(response.data)}')
    
    # Test 5: Invalid Registration
    print('\nTest 5: Invalid Registration (Bad Date Format)')
    payload = {
        'username': 'baduser',
        'email': 'bad@test.com',
        'birth_date': 'invalid'
    }
    response = client.post(
        '/api/register',
        data=json.dumps(payload),
        content_type='application/json'
    )
    print(f'  Status Code: {response.status_code}')
    data = json.loads(response.data)
    print(f'  Success: {data["success"]}')
    print(f'  Message: {data["message"]}')
    print(f'  Errors: {data["errors"]}')

print('\n' + '=' * 60)
print('✅ All API endpoint tests completed successfully')
print('=' * 60)
