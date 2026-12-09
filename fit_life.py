STANDART_WATER_BALANCE=30
WATER_SCALE=1000


print(' ')
user_name=str.title(input('Добро пожаловать в приложение "FitLife"!, введите свое имя: '))


# Ввод возраста с проверкой на целое число
while True:
    try:
        user_age=int(input(f'{user_name}, введите свой возраст:'))
        break
    except ValueError:
        print('Пожалуйста введите целое число')


# Ввод параметров тела с проверкой на дробное число с точкой
while True:
    try:
        user_height=float(input('Введите свой рост в метрах: '))
        while True:
            try:
                user_weight=float(input('Введите свой вес в кг: '))
                break
            except ValueError:
                print('Пожалуйста, введите дробное число используя точку как разделитель ')
        break
    except ValueError:
        print('Пожалуйста, введите дробное число используя точку как разделитель ')


#Расчет индекса массы тела
bmi=user_weight/(user_height**2)

#Расчет нормы воды в л
water_ml=user_weight*STANDART_WATER_BALANCE
water_l=water_ml/WATER_SCALE


print(f'{''}\n{'*'*11}ОТЧЕТ FitLife{'*'*11}')
print(f'Отчет для пользователя: {user_name} ({user_age} лет)')
print(f'Ваш индекс массы тела (ИМТ): {round(bmi,1)}')
print(f'Ваша рекомендуемая норма воды: {round(water_l,2)}')
print(f'{'*'*35}\n{' '}')
print(f'Будьте здоровы! Берегите себя и своих близких\n{' '}')




