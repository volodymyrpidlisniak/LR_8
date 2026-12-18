import random

# Задання діапазону і загадування числа
min_number = 1
max_number = 100
secret_number = random.randint(min_number, max_number)

# Цикл гри триває, поки користувач не вгадає число
while True:
    guess = int(input("Guess the number: "))

    if guess < secret_number:
        print("My number is more")
    elif guess > secret_number:
        print("My number is less")
    else:
        print("Congratulations! Number guessed!")
        break