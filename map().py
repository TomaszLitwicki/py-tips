num = [1,2,3,4]

# squared = []
#
# for i in num:
#     squared.append(i ** 2)

squared = list(map(lambda x: x ** 2, num))

print(num)
print(squared)