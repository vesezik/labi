try:
    age = int(input("Вік: "))
    print("Ваш вік:", age)
except ValueError:
    print("Це не число")
