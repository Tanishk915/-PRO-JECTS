import random

while True:

    choice = input("Choose one of them(yes/no)? ").lower()

    if choice == 'yes': 
        die1 = random.randint(1, 6)
        die2 = random.randint(1, 6)
        print(f"{die1}, {die2}")

    elif choice == 'no':
        print("thanks for playing.")
        break
    else:
        print("invalid choice")
