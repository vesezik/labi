try:
    n = float(input("Число: "))
except ValueError:
    print("Це не число")
else:
    print("Куб:", n * n * n)
