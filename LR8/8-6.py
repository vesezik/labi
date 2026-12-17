import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # працювати в папці цього файлу

count = 0
with open("mbox-short.txt", "r", encoding="utf-8") as f:
    for line in f:
        if "@" in line:
            print(line.strip())
            count = count + 1
print("Кількість:", count)
