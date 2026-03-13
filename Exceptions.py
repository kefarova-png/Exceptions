try:
    # Запрашиваем у пользователя ввод двух чисел
    num1 = float(input("Введите первое число и нажмите Enter  "))
    num2 = float(input("Введите второе число и нажмите Enter  "))

    # Пытаемся разделить первое число на второе
    result = num1 / num2
    print(f"Результат деления: {result}")

except ValueError:
    print("Ошибка: введено не число")
except ZeroDivisionError:
    print("Ошибка: деление на ноль недопустимо")
finally:
    print("Работа программы завершена")