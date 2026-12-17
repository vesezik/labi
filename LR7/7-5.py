try:
    text = input("Рядок: ")
    if text == "":
        raise ValueError
except ValueError:
    print("Ви нічого не ввели")
else:
    print("Довжина:", len(text))
