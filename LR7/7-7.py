answer = "так"
while answer == "так":
    try:
        a = float(input("Перше число: "))
        b = float(input("Друге число: "))
        op = input("Операція (+ - * /): ")
        if op == "+":
            print(a + b)
        elif op == "-":
            print(a - b)
        elif op == "*":
            print(a * b)
        elif op == "/":
            print(a / b)
        else:
            print("Некоректна операція")
    except ValueError:
        print("Це не число")
    except ZeroDivisionError:
        print("На нуль ділити не можна")
    answer = input("Ще одну операцію? (так/ні): ")
