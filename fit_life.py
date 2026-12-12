STANDART_WATER_BALANCE = 30
WATER_SCALE = 1000


user_name = str.title(input('Добро пожаловать!, Введите свое имя: '))


# Ввод возраста с проверкой на целое число
while True:
    try:
        user_age = int(input(f'{user_name}, введите свой возраст:'))
        if user_age <= 0:
            print('Пожалуйста введите число больше 0')
            continue
        break
    except ValueError:
        print('Пожалуйста введите целое число')


# Ввод веса пользователя с проверкой на дробное число с точкой
while True:
    try:
        user_weight = float(input('Введите свой вес в кг: '))
        if user_weight <= 0:
            print('Пожалуйста введите число больше 0')
            continue
        break
    except ValueError:
        print('Пожалуйста, введите дробное число с "."')


# Ввод роста пользователя с проверкой на дробное число с точкой
while True:
    try:
        user_height = float(input('Введите свой рост в метрах: '))
        if user_height <= 0:
            print('Пожалуйста введите число больше 0')
            continue
        break
    except ValueError:
        print('Пожалуйста, введите дробное число с "."')


# Расчет индекса массы тела
bmi = user_weight / (user_height**2)

# Расчет нормы воды в л
water_ml = user_weight * STANDART_WATER_BALANCE
water_l = water_ml / WATER_SCALE


print(f"{''}\n{'*' * 11}ОТЧЕТ FitLife{'*' * 11}")
print(f'Отчет для пользователя: {user_name} ({user_age} лет)')
print(f'Ваш индекс массы тела (ИМТ): {round(bmi, 1)}')
print(f'Ваша рекомендуемая норма воды: {round(water_l, 2)}')
print(f"{'*' * 35}\n{' '}")
print('Будьте здоровы! Берегите себя и своих близких\n')
