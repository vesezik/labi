total = 0
count = 0
n = int(input("Число: "))
while n != 0:
    total = total + n
    count = count + 1
    n = int(input("Число: "))
if count > 0:
    print("Середнє:", total / count)
