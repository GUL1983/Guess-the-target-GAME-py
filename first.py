import random

target = random.randint(1, 40)

while True:
    try:
        userChoice = input("Guess the target OR Quit(Q): ")
        if (userChoice.upper() == "Q"):
            break
        userChoice = int(userChoice)
        if (userChoice == target):
            print ("Success : correct guess")
            break
        elif(userChoice < target):
            print ("your number was too small, Take a bigger guess..")
        else:
            print ("your number was too big, Take a smaller guess..")   
    except ValueError:   
        print ("Invalid number! please enter a valid number")      


print ("-----GAME OVER-----")