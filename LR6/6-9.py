amount = float(input("Сума: "))
percent = float(input("Відсоток: "))
period = int(input("Років: "))
total = amount
for i in range(period):
    total = total + total * percent / 100
calculate_profit = round(total - amount)
print("Прибуток:", calculate_profit)
