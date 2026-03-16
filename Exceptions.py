try:
    # Запрашиваем у пользователя ввод двух чисел
    num_1 = float(input("Введите первое число и нажмите Enter  "))
    num_2 = float(input("Введите второе число и нажмите Enter  "))

    # Пытаемся разделить первое число на второе
    dividing_result = num_1 / num_2
    print(f"Результат деления: {dividing_result}")

except ValueError:
    print("Ошибка: введено не число. В следующий раз введите, пожалуйста, число")
except ZeroDivisionError:
    print("Ошибка: деление на ноль недопустимо")
finally:
    print("Работа программы завершена")