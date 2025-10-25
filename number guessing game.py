import random

number_to_guess = random.randint(1, 100)

while True:
    number = int(input("Guess the number between 1 to 100: "))
    if number_to_guess > number:
        print("the number is too low")

    elif number_to_guess < number:
        print("the number guessed is too high")

    elif number_to_guess == number:
        print("Congratulations! you guessed that right^ ")

    else:
        print(" error in the choice!")
        break