# 1. список квадратов первых 10 натуральных чисел
squares = [x**2 for x in range(1, 11)]
print("1.", squares)

# 2. словарь дней недели и их порядковых номеров
days = ["Понедельник", "Вторник", "Среда", "Четверг", "Пятница", "Суббота", "Воскресенье"]
days_dict = {day: i + 1 for i, day in enumerate(days)}
print("2.", days_dict)

# 3. множество тегов библиотек в нижнем регистре
libs = ["Django", "FastAPI", "Numpy", "PYTHON", "Pandas", "FASTAPI", "Python", "random"]
libs_set = {lib.lower() for lib in libs}
print("3.", libs_set)

# 4. список только четных чисел
numbers = [1, 3, 4, 87, 98, 15, 7, 4]
even_numbers = [num for num in numbers if num % 2 == 0]
print("4.", even_numbers)

# 5. словарь: числа от 1 до 5 и их факториалы
from math import factorial
factorials = {x: factorial(x) for x in range(1, 6)}
print("5.", factorials)