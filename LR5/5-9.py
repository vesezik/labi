count = int(input("Скільки квитків? "))
i = 0
total = 0
while i < count:
    age = int(input("Вік: "))
    row = int(input("Ряд: "))
    if age < 3:
        price = 0
    elif age <= 12:
        price = 100
    else:
        price = 200
    if row == 1:
        price = price * 1.2
    print("Квиток:", price, "грн")
    total = total + price
    i = i + 1
print("Разом:", total, "грн")
