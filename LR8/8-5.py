import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # працювати в папці цього файлу

filename = input("Enter a file name: ")
with open(filename, "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip().upper())
