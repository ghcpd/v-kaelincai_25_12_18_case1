from src.validators import validate_birth_date, validate_registration_data

print('=' * 60)
print('VALIDATORS MODULE VERIFICATION')
print('=' * 60)

# Test 1: ISO Format
result = validate_birth_date('1990-05-15')
print(f'\nTest 1: ISO Format (1990-05-15)')
print(f'  Valid: {result[0]}, Message: {result[1]}')

# Test 2: US Format
result = validate_birth_date('05/15/1990')
print(f'\nTest 2: US Format (05/15/1990)')
print(f'  Valid: {result[0]}, Message: {result[1]}')

# Test 3: European Format
result = validate_birth_date('15/05/1990')
print(f'\nTest 3: European Format (15/05/1990)')
print(f'  Valid: {result[0]}, Message: {result[1]}')

# Test 4: Invalid Format
result = validate_birth_date('not-a-date')
print(f'\nTest 4: Invalid Format (not-a-date)')
print(f'  Valid: {result[0]}, Message: {result[1]}')

# Test 5: Future Date
result = validate_birth_date('2030-01-01')
print(f'\nTest 5: Future Date (2030-01-01)')
print(f'  Valid: {result[0]}, Message: {result[1]}')

# Test 6: Complete Registration
print(f'\n\nTest 6: Complete Registration (Chrome format)')
result = validate_registration_data('testuser', 'test@example.com', '1990-05-15')
print(f'  Valid: {result["valid"]}, Errors: {result["errors"]}')

print(f'\nTest 7: Complete Registration (Safari format)')
result = validate_registration_data('safariuser', 'safari@example.com', '05/15/1990')
print(f'  Valid: {result["valid"]}, Errors: {result["errors"]}')

# Test 8: European Registration
print(f'\nTest 8: Complete Registration (European format)')
result = validate_registration_data('eurouser', 'euro@example.com', '15/05/1990')
print(f'  Valid: {result["valid"]}, Errors: {result["errors"]}')

print('\n' + '=' * 60)
print('✅ All validator tests executed successfully')
print('=' * 60)
