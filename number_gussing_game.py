
import random

username = input("ENTER YOUR NAME: ")
print(f"\nWELCOME {username}!")

while True:

    print("\n----- SELECT DIFFICULTY LEVEL -----")
    print("1: EASY")
    print("2: MEDIUM")
    print("3: HARD")

    try:
        levels = int(input("Enter your choice: "))
    except ValueError:
        print("Please enter a valid number!")
        continue

    if levels == 1:
        bot = random.randint(1, 20)
        attempts = 10
        limit = 20
        print("\nEASY LEVEL: Guess a number between 1 and 20")

    elif levels == 2:
        bot = random.randint(1, 50)
        attempts = 8
        limit = 50
        print("\nMEDIUM LEVEL: Guess a number between 1 and 50")

    elif levels == 3:
        bot = random.randint(1, 100)
        attempts = 5
        limit = 100
        print("\nHARD LEVEL: Guess a number between 1 and 100")

    else:
        print("Invalid choice! Please select 1, 2 or 3.")
        continue

    print(f"YOU HAVE {attempts} LIFELINES.")

    while attempts > 0:

        try:
            user = int(input("\nENTER YOUR GUESS: "))
        except ValueError:
            print("Please enter a valid number!")
            continue

        if user < 1 or user > limit:
            print(f"Please guess a number between 1 and {limit}!")
            continue

        if bot == user:
            print("\nWOW!!! YOUR GUESS IS CORRECT!")
            break

        elif bot < user:
            print("YOUR GUESS IS TOO HIGH!")

        else:
            print("YOUR GUESS IS TOO LOW!")

        attempts -= 1

        if attempts > 0:
            print(f"TRY AGAIN! YOU HAVE {attempts} LIFELINES LEFT.")

    if attempts == 0:
        print("\nGAME OVER!")
        print(f"THE CORRECT NUMBER WAS {bot}.")

    play_again = input(
        "\nDO YOU WANT TO PLAY AGAIN? (YES/NO): "
    ).lower().strip()

    if play_again != "yes":
        print("\nTHANKS FOR PLAYING!")
        break
