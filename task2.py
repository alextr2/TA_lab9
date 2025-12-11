
numbers = []


n = int(input("Скільки чисел додати в список? "))
for _ in range(n):
    x = int(input("Введи число: "))
    numbers.append(x)          


print("Список чисел:", numbers)
print("Елементи по одному:")
for item in numbers:
    print(item)


months = [
    "Січень", "Лютий", "Березень", "Квітень",
    "Травень", "Червень", "Липень", "Серпень",
    "Вересень", "Жовтень", "Листопад", "Грудень"
]

days_in_month = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]   

print("\nКалендар (місяць — кількість днів):")
for i in range(12):
    print(months[i], "- днів:", days_in_month[i])
