import random
system = random.randint(1, 100)


while True:
    user = input("Guess the number between 1 to 100: ")
    try:
        user = int(user)
    except ValueError:
        print("Please enter a valid input")
        continue
    
    if user > 100 or user < 1:
        print("Please enter a valid input")
        continue
    if user == system:
        print("🎉 You won the Game! Thanks for playing")
        break
    elif user > system:
        print("too high!")
    elif user < system:
        print("too low!")