import random

lowest_numb = 1
highest_numb = 100
is_running = True
guesses = 0
answer = random.randint(lowest_numb, highest_numb)
again = False

while is_running:
    guess = input(f"Guess a number between {lowest_numb} and {highest_numb}:")

    if guess.isdigit():
        guess = int(guess)
        guesses += 1
        if guess > highest_numb or guess < lowest_numb:
            print("That number is out of range")
        elif guess > answer:
            print("That number is too high")
        elif guess < answer:
            print("That number is too low")
        else:
            print("That number is correct")
            print(f'Number of guesses: {guesses}')
            guesses = 0
            resume = input("Do you want to play again? (Y/N)").lower()
            if resume == "y":
                    again = True
            else:
                print("Thank you for playing")
                is_running = False
    else:
        print("Invalid Guess. Try again.")
        print(f"Guess a number between {lowest_numb} and {highest_numb}:")
