import random

def rock_paper():
    choice1 = input("Enter your choice (rock, paper, scissors): ")
    choice2 = random.choice(["rock", "paper", "scissors"])
    choices = {"player": choice1, "computer": choice2}

    return choices

userChoice = rock_paper()
print("result:", userChoice)

def who_won(player,computer):

    if player == computer:
        return "tie"
    elif (player == "rock" and computer == "scissors") or (player == "paper" and computer == "rock") or (player == "scissors" and computer == "paper"):
        return "player"
    else:
        return "computer"

results = who_won(userChoice["player"] , userChoice["computer"])
print("Winner:", results)