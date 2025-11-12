# # bu nomli funksiya
# def hisobla(x,y):
#     return x + y
# print(f"bu nomli funksiya {hisobla(4,2)}")


# # bu nomsiz funksiya
# qoshish = lambda x, y: x + y
# print(f"Nu nomsiz funksiya {qoshish("Hello", "World")}")



# def fun(n):
#     # Generatorlar bu range
#     # iterallar bu for x sikl in 
#     for x in range(n):
#         print(x)
# print(fun(5))
numbers = [0,1, 2, 3, 4, 5, 6]

result = filter(lambda x: x % 2 == 0, numbers)

print(list(result))
