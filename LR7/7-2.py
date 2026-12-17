try:
    a = float(input("Перше число: "))
    b = float(input("Друге число: "))
except ValueError:
    print("Це не число")
else:
    print("Сума:", a + b)
