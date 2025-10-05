import random

emoji_map = {
    "rock": "🪨",
    "paper": "📃",
    "scissor": "✂️"
}

while True:
    system = random.choice(["rock", "paper", "scissor"])
    user = input("rock, paper, scissor?: ").lower().strip()
    
    if user == system:
        print("It's a Draw!")

    elif user == "scissor":
       if system == "paper":
           print(f"System choose {emoji_map[system]}")
           print("You win the Game!")
       elif system == "rock":
           print(f"System choose {emoji_map[system]}")
           print("You loose the Game!")
           
    elif user == "paper":
        if system == "rock":
            print(f"System choose {emoji_map[system]}")
            print("You win the game!")
        elif system == "scissor":
            print(f"System choose {emoji_map[system]}")
            print("You loose the game!")

    elif user == "rock":
        if system == "scissor":
            print(f"System choose {emoji_map[system]}")
            print("You win the game!")
        elif system == "paper":
            print(f"System choose {emoji_map[system]}")
            print("You loose the game!")

        else:
            print("Invalid input! Please choose rock, paper, or scissor.")

    while True:
        choice = input("Continue? y/n: ").lower().strip()
        if choice == "y":
            break
        elif choice == "n":
            print("Thanks for playing! Goodbye 👋")
            exit()
        else:
            print("Invalid input! Please choose y/n")