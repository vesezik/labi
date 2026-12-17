import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # працювати в папці цього файлу

longest = ""
with open("mbox-short.txt", "r", encoding="utf-8") as f:
    for line in f:
        print("Символів:", len(line.strip()))
        for word in line.split():
            if len(word) > len(longest):
                longest = word
print("Найдовше слово:", longest)
