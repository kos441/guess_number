from random import randint

rand_num = randint(1, 100)

while True:
    user_num = int(input('Введите число от 1 до 100: '))
    if user_num == rand_num:
        print('Вы угадали!')
        break
    elif user_num < rand_num:
        print('Выше число меньше...')
    elif user_num > rand_num:
        print('Ваше число больше...')

