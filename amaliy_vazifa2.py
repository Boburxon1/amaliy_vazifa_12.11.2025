word = ["python", "djAnGo", "API", "developer"]

lower_words = list(map(lambda x: x.lower(), word))
print(lower_words)

capitalized_words = list(map(lambda x: x.capitalize(), lower_words))
print(capitalized_words)
