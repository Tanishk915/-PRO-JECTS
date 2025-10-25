import random

emojis = {'rock' : '💎', 'paper' : '📃', 'scissor' : '✂️'}
choice = ['rock' , 'paper' , 'scissor']

while True:
    user_choice = input("Choose one of them (rock/paper/scissor)\n").lower()
    if user_choice not in choice:
        print("Invalid user_choice")
    
    AI_choice = random.choice(choice)

    print(f" you choose {emojis[user_choice]}")
    print(f"AI choose{emojis[AI_choice]}")

    if user_choice == AI_choice :
        print("Tie!")
    elif( 
        (user_choice == 'rock' and AI_choice == 'scissor') or 
        (user_choice == 'scissor' and AI_choice == 'paper') or
        (user_choice == 'paper' and AI_choice == 'rock' )
    ):
        print("YOU WIN")
    else:
        print("YOU LOOSE!")

    should_continue = input("Should we continue (y/n)?")
    if should_continue == 'n':
        break




    
