import random
while True:
    useraction = input("Enter a choice between (rock,paper,scissors)")
    possibleactions = ["rock","paper",("scissors")]
    com = random.choice (possibleactions)
    print(f"\n you chose {useraction} computer chose {com}")
    if useraction == com:
        print("You both chose the same its a  tie")
    elif useraction == "rock":
        if com =="scissors":
            print("you win")
        else:
            print("you lose")
    elif useraction == "scissors":
        if com == "paper":
            print("you win")
        else:
            print("you lose")
    playagain = input("play again? (y/n)")
    if playagain != "y":
        break