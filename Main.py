from sps_game import play_sps
from dice_game import play_dice

while True:
    print("\n===== 🎮 GAME MENU =====")
    print("1. Stone Paper Scissors")
    print("2. Dice Game")
    print("3. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("\n😎 Starting Stone Paper Scissors...")
        play_sps()

    elif choice == 2:
        print("\n🎲 Rolling Dice...")
        play_dice()

    elif choice == 3:
        print("👋 Bye! Thanks for playing!")
        break

    else:
        print("😜 Wrong choice! Try again.")