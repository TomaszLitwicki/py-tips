# Tuples are hashable

coords = set()

a = (1,2)
b = (2,2)

coords.add(a)
coords.add(a)
coords.add(b)
coords.add(a)

#print(coords)
# Memory Sharing

print (id(a))
print (id(b))

if id(a) == id(b):
    print('THE SAME')
else:
    print('different...')

#Packing and unpacking

a, b, c = (1, 2, 3)

print(a)
print(b)
print(c)

nums = a, b, c
print(nums)