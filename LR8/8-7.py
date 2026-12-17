import os
os.chdir(os.path.dirname(os.path.abspath(__file__)))  # працювати в папці цього файлу

total = 0
positive = 0
negative = 0
with open("feedback.txt", "r", encoding="utf-8") as f, \
     open("positive.txt", "w", encoding="utf-8") as p, \
     open("negative.txt", "w", encoding="utf-8") as n:
    for line in f:
        if line.startswith("Positive"):
            p.write(line)
            positive = positive + 1
            total = total + 1
        elif line.startswith("Negative"):
            n.write(line)
            negative = negative + 1
            total = total + 1
with open("feedback_analysis.txt", "w", encoding="utf-8") as f:
    f.write("Total feedbacks: " + str(total) + "\n")
    f.write("Positive: " + str(positive) + "\n")
    f.write("Negative: " + str(negative) + "\n")
print("Всього:", total)
print("Позитивних:", positive)
print("Негативних:", negative)
