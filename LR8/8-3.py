import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # працювати в папці цього файлу

not_t = 0
end_d = 0
big = 0
with open("poetry.txt", "r", encoding="utf-8") as f:
    for line in f:
        line = line.strip()
        if not line.startswith("T"):
            not_t = not_t + 1
        if line.endswith("d"):
            end_d = end_d + 1
        for word in line.split():
            if word[0].isupper():
                big = big + 1
print("Не починаються з T:", not_t)
print("Закінчуються на d:", end_d)
print("Слів з великої літери:", big)
