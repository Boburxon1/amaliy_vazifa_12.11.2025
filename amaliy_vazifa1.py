square = lambda x: x ** 2
cube = lambda x: x ** 3
sqrt = lambda x: x ** 0.5

numbers = [1, 2, 3, 4, 5]

print(list(map(square, numbers)))
print(list(map(cube, numbers)))
print(list(map(sqrt, numbers)))
