import random
print("\n---RPS Game---")
print("Exit=0")
print("Rock=1")
print("Paper=2")
print("Scissors=3")
score=0
scorecom=0
while True:
    computer=random.randint(1,3)
    try:
        choice=int(input("Rock, Paper, Scissors....."))
    except:
        print("Invalid Option!")
        continue
    if choice == computer:
        print("Its a draw!")
    elif ( choice ==1 and computer ==3) or\
         (choice == 2 and computer == 1) or\
         (choice == 3 and computer == 2):
        print("You won!")
        score += 1
        print("Score:",score)
    elif choice == 0:
        print("Your Score:",score)
        print("Computer's Score:",scorecom)
        if score >scorecom:
            print("You Win!!")
        elif score==scorecom:
            print("Its A Draw!")
        else:
            print("You Lose....")
        print("Thanks for playing, Hope to see you again!!!")
        break
    else:
        print("Computer Win!")
        scorecom += 1
        print("Computer score:",scorecom)

    