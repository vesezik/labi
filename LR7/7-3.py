try:
    n = int(input("Число: "))
except ValueError:
    print("Це не ціле число")
else:
    if n % 2 == 0:
        print("Парне")
    else:
        print("Непарне")
