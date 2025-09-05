import random   


choice = {0 : "gun", -1: "snake", 1 : "water"}

rules = {
0 : 1,
1 : -1,
-1 : 0, 
}

computer = random.choice(list(choice.keys()))     


you = int(input("enter your choice ( 0 for gun, -1 for snake, 1 for water) "))


print(f"Your chose {choice[you]} \ncomputer chose{choice[computer]}")

# decide winner
if you == computer:
    print("It's a draw")

elif rules[you] == computer:
    print("You win")

else:
    print("It's a draw")