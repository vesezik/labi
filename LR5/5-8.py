op = input("Операція (+ - * /) або exit: ")
while op != "exit":
    a = float(input("Перше число: "))
    b = float(input("Друге число: "))
    if op == "+":
        print(a + b)
    elif op == "-":
        print(a - b)
    elif op == "*":
        print(a * b)
    elif op == "/" and b != 0:
        print(a / b)
    else:
        print("Помилка")
    op = input("Операція (+ - * /) або exit: ")
