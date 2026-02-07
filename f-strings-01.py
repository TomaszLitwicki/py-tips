var = None
var1 = 'dog'
var2 = 1000

print(f'{var1 = }')
print(f'{var2 = }')
print()

try:
    print(f'{float(var) = }')
except (ValueError, TypeError) as e:
    print(f'Bad input: {repr(e)}')
    print('Please enter a valid number.')
