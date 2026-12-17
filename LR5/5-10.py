import random

secret = random.randint(1, 100)
while True:
    answer = input("Вгадайте число (або exit): ")
    if answer == "exit":
        break
    if not answer.isdigit():
        print("Це не число")
    elif int(answer) < secret:
        print("Загадане число більше")
    elif int(answer) > secret:
        print("Загадане число менше")
    else:
        print("Вгадали!")
