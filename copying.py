from copy import deepcopy

a = [0, ['a', 'b'], 2]

b = deepcopy(a)

print(id(a))
print(id(b))

b[1][0] = 'bob'

if id(a) == id(b):
    print('THE SAME')
else:
    print('different...')

print(f'{a = }')
print(f'{b = }')