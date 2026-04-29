import random

def play_sps():
    choices = ["stone", "paper", "scissors"]

    user = input("Enter stone/paper/scissors: ").lower()
    computer = random.choice(choices)

    print("🤖 Computer chose:", computer)

    if user == computer:
        print("😐 Same pinch! It's a draw!")
    elif (user == "stone" and computer == "scissors") or \
         (user == "paper" and computer == "stone") or \
         (user == "scissors" and computer == "paper"):
        print("🔥 You smashed it! You win!")
    else:
        print("😂 Oops! Computer wins!")