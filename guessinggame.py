import random
def number_guessing_game():
    target_number = 5
    while True:
        try:
            guess = int(input("guess a number between 0 and 10: "))
            if guess < target_number:
                print("your number is lower than the actual number")
            elif guess > target_number:
                print("your number is higher than the actual number")
            else:
                print("corrent number")
            break
        except ValueError:
            print("Invalid number, enter an integer")
number_guessing_game()