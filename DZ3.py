print("=== Завдання 1 ===")
a = float(input("Введіть перше число: "))
b = float(input("Введіть друге число: "))
c = float(input("Введіть третє число: "))

choice = input("Виберіть: sum (сума) або mul (добуток): ")

if choice == "sum":
    print("Сума:", a + b + c)
elif choice == "mul":
    print("Добуток:", a * b * c)
else:
    print("Невірний вибір")


print("\n=== Завдання 2 ===")
a = float(input("Введіть перше число: "))
b = float(input("Введіть друге число: "))
c = float(input("Введіть третє число: "))

choice = input("Виберіть: max, min або avg: ")

if choice == "max":
    print("Максимум:", max(a, b, c))
elif choice == "min":
    print("Мінімум:", min(a, b, c))
elif choice == "avg":
    print("Середнє:", (a + b + c) / 3)
else:
    print("Невірний вибір")


print("\n=== Завдання 3 ===")
grade = int(input("Введіть оцінку (1-5): "))

if grade == 1:
    print("Дуже погано")
elif grade == 2:
    print("Погано")
elif grade == 3:
    print("Задовільно")
elif grade == 4:
    print("Добре")
elif grade == 5:
    print("Відмінно")
else:
    print("Невірна оцінка")


print("\n=== Завдання 4 ===")
meters = float(input("Введіть кількість метрів: "))
print("1 - Мілі, дюйми або ярди (одна одиниця)")
print("2 - Усі три: милі, дюйми, ярди")
print("3 - Кілометри та сантиметри")

choice = input("Ваш вибір (1/2/3): ")

if choice == "1":
    unit = input("Виберіть: miles / inches / yards: ")
    if unit == "miles":
        print("Милі:", meters / 1609)
    elif unit == "inches":
        print("Дюйми:", meters * 39.37)
    elif unit == "yards":
        print("Ярди:", meters * 1.094)
    else:
        print("Невірна одиниця")

elif choice == "2":
    print("Милі:", meters / 1609)
    print("Дюйми:", meters * 39.37)
    print("Ярди:", meters * 1.094)

elif choice == "3":
    print("Кілометри:", meters / 1000)
    print("Сантиметри:", meters * 100)

else:
    print("Невірний вибір")


print("\n=== Завдання 5 ===")
a = float(input("Введіть перше число: "))
b = float(input("Введіть друге число: "))

print("Операції: +  -  *  /  %  **")
op = input("Виберіть операцію: ")

if op == "+":
    print("Результат:", a + b)
elif op == "-":
    print("Результат:", a - b)
elif op == "*":
    print("Результат:", a * b)
elif op == "/":
    print("Результат:", a / b)
elif op == "%":
    print("Результат:", a % b)
elif op == "**":
    print("Результат:", a ** b)
else:
    print("Невірна операція")


print("\n=== Завдання 6 ===")
num = input("Введіть тризначне число: ")

if len(num) == 3:
    if num[0] == num[1] == num[2]:
        print("Всі цифри однакові")
    else:
        print("Цифри різні")
else:
    print("Це не тризначне число")
