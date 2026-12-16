from random import randint
random_num = randint(1, 100)
print("Я загадал число от 1 до 100. Попробуй угадать!")
while True:
    try:
        guess = int(input("Твой вариант: "))
    except ValueError:
        print("Пожалуйста, введи целое число.")
        continue
    if guess < random_num:
        print("Больше")
    elif guess > random_num:
        print("Меньше")
    else:
        print("Угадал!")
        break
