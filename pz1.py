# 1. Вывести на экран приветственное сообщение
print("Hello, world!!")

# 2. Запросить имя пользователя и вывести персональное приветствие
name = input("Введите ваше имя: ")
print(f"Привет, {name}!")

# 3. Запросить два числа от пользователя и вывести их сумму
num1 = float(input("Введите первое число: "))
num2 = float(input("Введите второе число: "))
sum_result = num1 + num2
print(f"Сумма чисел: {sum_result}")

# 4. Запросить два числа и выполнить основные арифметические операции
a = float(input("Введите первое число для операций: "))
b = float(input("Введите второе число для операций: "))

print(f"Сложение: {a} + {b} = {a + b}")
print(f"Вычитание: {a} - {b} = {a - b}")
print(f"Умножение: {a} × {b} = {a * b}")

if b != 0:
    print(f"Деление: {a} ÷ {b} = {a / b}")
    print(f"Целочисленное деление: {a} // {b} = {a // b}")
    print(f"Остаток от деления: {a} % {b} = {a % b}")
else:
    print("Деление на ноль невозможно!")

print(f"Возведение в степень: {a} ^ {b} = {a ** b}")

# 5. Проверить, является ли число чётным или нечётным
number = int(input("Введите число для проверки на чётность: "))
if number % 2 == 0:
    print(f"Число {number} является чётным")
else:
    print(f"Число {number} является нечётным")

# 6. Определить знак введённого числа
number_sign = float(input("Введите число для определения знака: "))
if number_sign > 0:
    print(f"Число {number_sign} положительное")
elif number_sign < 0:
    print(f"Число {number_sign} отрицательное")
else:
    print("Это ноль")

# 7. Составить таблицу умножения для введённого числа
mult_number = int(input("Введите число для таблицы умножения: "))
print(f"Таблица умножения для числа {mult_number}:")
for i in range(1, 11):
    print(f"{mult_number} × {i} = {mult_number * i}")

# 8. Вычислить факториал заданного числа
factorial_num = int(input("Введите число для вычисления факториала: "))
factorial = 1
if factorial_num < 0:
    print("Факториал отрицательного числа не определён")
elif factorial_num == 0:
    print("Факториал 0 равен 1")
else:
    for i in range(1, factorial_num + 1):
        factorial *= i
    print(f"Факториал числа {factorial_num} равен {factorial}")

# 9. Определить, является ли число простым
prime_num = int(input("Введите число для проверки на простоту: "))
is_prime = True

if prime_num <= 1:
    is_prime = False
else:
    for i in range(2, int(prime_num ** 0.5) + 1):
        if prime_num % i == 0:
            is_prime = False
            break

if is_prime:
    print(f"Число {prime_num} является простым")
else:
    print(f"Число {prime_num} не является простым")

# 10. Найти наименьшее и наибольшее число из трёх введённых чисел
num1 = float(input("Введите первое число: "))
num2 = float(input("Введите второе число: "))
num3 = float(input("Введите третье число: "))

maximum = max(num1, num2, num3)
minimum = min(num1, num2, num3)

print(f"Наибольшее число: {maximum}")
print(f"Наименьшее число: {minimum}")
