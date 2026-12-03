import operator

OPERATIONS = {
    "+": operator.add,
    "-": operator.sub,
    "*": operator.mul,
    "/": operator.truediv,
    "**": operator.pow,
    "%": operator.mod,
}


def get_num(prompt):
    """Функция безопасного ввода числа с возможностью выхода."""
    while True:
        user_input = input(prompt).strip()
        if user_input.lower() == "q":
            print("Выход из калькулятора.")
            return "q"
        try:
            return float(user_input)
        except ValueError:
            print("Вы ввели не число, попробуйте еще раз!")


print("Калькулятор на Python.")
print("Если хотите выйти, введите 'q' в любом поле.")

while True:
    # Блок получения двух чисел и операнда
    char = input(f"Введите операцию ({', '.join(OPERATIONS.keys())}): ").strip()

    if char.lower() == "q":
        print("Выход из калькулятора.")
        break

    first_num = get_num("Введите первое число: ")
    if first_num == "q":
        break

    second_num = get_num("Введите второе число: ")
    if second_num == "q":
        break

    if char in OPERATIONS:

        calc_function = OPERATIONS[char]

        # Блок вывода
        try:
            result = calc_function(first_num, second_num)
            if isinstance(result, float) and result.is_integer():
                result = int(result)
            print(f"Результат: {result}")
        except ZeroDivisionError:
            print("Ошибка! Деление на ноль недопустимо")
        except OverflowError:
            print("Ошибка! Слишком большое число для вычисления")

    else:
        print("Неизвестный оператор")

    print("-" * 30)
