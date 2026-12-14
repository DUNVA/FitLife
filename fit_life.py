STANDART_WATER_BALANCE = 30
WATER_SCALE = 1000
UPPER_STRING_LENGTH = 11
LOWER_STRING_LENGTH = 35

user_name = str.title(input('Добро пожаловать!, Введите свое имя: '))


# Ввод возраста с проверкой на целое число
while True:
    try:
        user_age = int(input(f'{user_name}, введите свой возраст:'))
    except ValueError:
        print('Пожалуйста введите целое число')
    if user_age <= 0:
        print('Пожалуйста введите число больше 0')
        continue
    break


# Ввод веса пользователя с проверкой на дробное число с точкой
while True:
    try:
        user_weight = float(input('Введите свой вес в кг: '))
    except ValueError:
        print('Пожалуйста, введите дробное число с "."')
    if user_weight <= 0:
        print('Пожалуйста введите число больше 0')
        continue
    break


# Ввод роста пользователя с проверкой на дробное число с точкой
while True:
    try:
        user_height = float(input('Введите свой рост в метрах: '))
    except ValueError:
        print('Пожалуйста, введите дробное число с "."')
    if user_height <= 0:
        print('Пожалуйста введите число больше 0')
        continue
    break


# Расчет индекса массы тела
body_mass_index = user_weight / (user_height**2)

# Расчет нормы воды в л
water_ml = user_weight * STANDART_WATER_BALANCE
water_l = water_ml / WATER_SCALE


print(f"{''}\n{'*' * UPPER_STRING_LENGTH}ОТЧЕТ FitLife{'*' * UPPER_STRING_LENGTH}")
print(f'Отчет для пользователя: {user_name} ({user_age} лет)')
print(f'Ваш индекс массы тела (ИМТ): {round(body_mass_index, 1)}')
print(f'Ваша рекомендуемая норма воды: {round(water_l, 2)}')
print(f"{'*' * LOWER_STRING_LENGTH}\n{' '}")
print('Будьте здоровы! Берегите себя и своих близких\n')
