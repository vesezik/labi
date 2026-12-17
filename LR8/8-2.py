import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # працювати в папці цього файлу

lines = 0
symbols = 0
with open("data.txt", "w", encoding="utf-8") as f:
    text = input("Рядок: ")
    while text != "":
        f.write(text + "\n")
        lines = lines + 1
        symbols = symbols + len(text)
        text = input("Рядок: ")
print("Рядків:", lines)
print("Символів:", symbols)
