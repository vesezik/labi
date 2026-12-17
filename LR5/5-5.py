product = 1
n = int(input("Число: "))
while n >= 0:
    if n > 0:
        product = product * n
    n = int(input("Число: "))
print("Добуток:", product)
