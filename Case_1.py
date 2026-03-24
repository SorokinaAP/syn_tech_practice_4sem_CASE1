import calendar
from datetime import date

def get_number(prompt, min_value=1, max_value=None):
    """Запрашивает число с проверками на пустой ввод, тип данных и диапазон"""
    while True:
        user_input = input(prompt)

        if user_input.strip() == '':
            print("Ошибка: поле не может быть пустым! Попробуйте снова.")
            continue

        try:
            number = int(user_input)
        except ValueError:
            print(f"Ошибка: '{user_input}' - это не число! Введите целое число.")
            continue

        if number < min_value:
            print(f"Ошибка: число должно быть не меньше {min_value}! Попробуйте снова.")
            continue

        if max_value is not None and number > max_value:
            print(f"Ошибка: число должно быть не больше {max_value}! Попробуйте снова.")
            continue

        return number

def get_day():
    """Запрашивает день рождения (1-31)"""
    return get_number("Введите день рождения (число от 1 до 31): ", min_value=1, max_value=31)

def get_month():
    """Запрашивает месяц рождения (1-12)"""
    return get_number("Введите месяц рождения (число от 1 до 12): ", min_value=1, max_value=12)

def get_year():
    """Запрашивает год рождения (1900 - текущий год)"""
    current_year = date.today().year
    return get_number(f"Введите год рождения (от 1900 до {current_year}): ",
                      min_value=1900, max_value=current_year)

def is_valid_date(year, month, day):
    """Проверяет, существует ли дата (например, 30 февраля не существует)"""
    try:
        date(year, month, day)
        return True
    except ValueError:
        return False

def get_valid_date():
    """Цикл для повторного ввода, пока пользователь не введет корректную дату"""
    while True:
        day = get_day()
        month = get_month()
        year = get_year()

        if is_valid_date(year, month, day):
            return day, month, year
        else:
            print(f"\nОшибка: даты {day}.{month}.{year} не существует в календаре!")
            print("Попробуйте еще раз.\n")

def get_weekday(year, month, day):
    """Определяет день недели по дате"""
    weekday_num = calendar.weekday(year, month, day)
    weekdays = ['Понедельник', 'Вторник', 'Среда',
                'Четверг', 'Пятница', 'Суббота', 'Воскресенье']
    return weekdays[weekday_num]

def is_leap_year(year):
    """Проверяет, високосный ли год"""
    if calendar.isleap(year):
        return "високосный"
    else:
        return "не високосный"

def calculate_age(year, month, day):
    """Вычисляет полный возраст пользователя"""
    today = date.today()
    age = today.year - year

    # Если день рождения в этом году еще не наступил, вычитаем 1
    if (month, day) > (today.month, today.day):
        age -= 1

    return age

def get_star_patterns():
    """Возвращает словарь с рисунками цифр и точки из звездочек (5 строк на символ)"""
    return {
        '0': [
            " *** ",
            "*   *",
            "*   *",
            "*   *",
            " *** "
        ],
        '1': [
            "  *  ",
            " **  ",
            "  *  ",
            "  *  ",
            " *** "
        ],
        '2': [
            " *** ",
            "*   *",
            "   * ",
            "  *  ",
            "*****"
        ],
        '3': [
            " *** ",
            "*   *",
            "   **",
            "*   *",
            " *** "
        ],
        '4': [
            "*   *",
            "*   *",
            "*****",
            "    *",
            "    *"
        ],
        '5': [
            "*****",
            "*    ",
            "**** ",
            "    *",
            "**** "
        ],
        '6': [
            " *** ",
            "*    ",
            "**** ",
            "*   *",
            " *** "
        ],
        '7': [
            "*****",
            "    *",
            "   * ",
            "  *  ",
            " *   "
        ],
        '8': [
            " *** ",
            "*   *",
            " *** ",
            "*   *",
            " *** "
        ],
        '9': [
            " *** ",
            "*   *",
            " ****",
            "    *",
            " *** "
        ],
        '.': [
            "    ",
            "    ",
            "    ",
            " ** ",
            " ** "
        ]
    }

def format_date_with_stars(day, month, year):
    """Рисует дату в формате ДД.ММ.ГГГГ звездочками, возвращает 5 строк"""
    stars = get_star_patterns()

    # Разбиваем дату на отдельные символы
    day_str = f"{day:02d}"
    month_str = f"{month:02d}"
    year_str = f"{year}"

    # Собираем символы по порядку: ДД.ММ.ГГГГ
    chars = []
    chars.append(day_str[0])
    chars.append(day_str[1])
    chars.append('.')
    chars.append(month_str[0])
    chars.append(month_str[1])
    chars.append('.')
    for digit in year_str:
        chars.append(digit)

    # Создаем 5 пустых строк
    result = ["", "", "", "", ""]

    # Для каждого символа добавляем его рисунок к каждой строке
    for char in chars:
        pattern = stars[char]
        for row in range(5):
            result[row] += pattern[row] + " "

    return result

def print_star_display(date_rows):
    """Выводит рисунок даты с отступом 4 пробела"""
    indent = "    "
    for row in date_rows:
        print(indent + row)

def main():
    """Главная функция программы"""
    print()
    print("ПРОГРАММА-КАЛЕНДАРЬ С ЭЛЕКТРОННЫМ ТАБЛО")
    print()
    print("Введите свою дату рождения, и программа:")
    print("- определит день недели")
    print("- проверит, был ли год високосным")
    print("- посчитает Ваш возраст")
    print("- нарисует дату на электронном табло в формате ДД.ММ.ГГГГ звездочками (*)")
    print()

    # Ввод даты (цикл продолжается до корректного ввода)
    print("ВВЕДИТЕ СВОЮ ДАТУ РОЖДЕНИЯ:")
    print()

    day, month, year = get_valid_date()

    # Вычисления
    weekday = get_weekday(year, month, day)
    leap_status = is_leap_year(year)
    age = calculate_age(year, month, day)

    # Вывод результатов
    print()
    print("РЕЗУЛЬТАТЫ")
    print()

    print(f"Дата рождения: {day:02d}.{month:02d}.{year}")
    print(f"День недели: {weekday}")
    print(f"Год был: {leap_status}")
    print(f"Сейчас вам полных лет: {age}")

    # Вывод даты на электронном табло
    print()
    print("ЭЛЕКТРОННОЕ ТАБЛО (формат ДД.ММ.ГГГГ)")
    print()
    print(" ===============================================================  ")
    print()

    star_rows = format_date_with_stars(day, month, year)
    print_star_display(star_rows)

    print()
    print(" ===============================================================  ")
    
    # Обычная запись для сравнения
    print()
    print(f"Обычная запись: {day:02d}.{month:02d}.{year}")

    # Дополнительная информация
    today = date.today()
    next_birthday = date(today.year, month, day)
    if next_birthday < today:
        next_birthday = date(today.year + 1, month, day)

    days_until = (next_birthday - today).days
    print()
    print(f"До следующего дня рождения осталось {days_until} дней")
    print()
    print("Программа завершена")
    print()
    input("Нажмите Enter для выхода...")
if __name__ == "__main__":
    main()