try:
    n = float(input("Число: "))
    if n < 0:
        print("Число від'ємне")
    else:
        print("Корінь:", n ** 0.5)
except ValueError:
    print("Це не число")
finally:
    print("Процес завершено")
