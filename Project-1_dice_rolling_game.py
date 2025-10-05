import random

while True:
    Choice = input("Roll the dice? (y/n): ").lower()
    
    if Choice == "y":
        system1 = random.randint(1,6)
        system2 = random.randint(1,6)
        print(f"{system1, system2}")
    elif Choice == "n":
        print("Thanks for Playing!")
        break
    else:
        print("Invalid Input")