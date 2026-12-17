result = None
operand = None
operator = None
wait_for_number = True

while True:
    value = input(">>> ")
    if wait_for_number:
        try:
            operand = float(value)
        except ValueError:
            print("Це не число")
            continue
        if result is None:
            result = operand
        elif operator == "+":
            result = result + operand
        elif operator == "-":
            result = result - operand
        elif operator == "*":
            result = result * operand
        elif operand != 0:
            result = result / operand
        else:
            print("На нуль ділити не можна")
            continue
        wait_for_number = False
    elif value == "=":
        print("Result:", result)
        break
    elif value == "+" or value == "-" or value == "*" or value == "/":
        operator = value
        wait_for_number = True
    else:
        print("Це не оператор")
