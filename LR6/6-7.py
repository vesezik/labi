text = input("Рядок: ")
result = ""
for i in range(0, len(text), 2):
    result = result + text[i]
print(result)
