import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # працювати в папці цього файлу

name = input("Ім'я та прізвище: ")
with open("name.txt", "w", encoding="utf-8") as f:
    f.write(name)
