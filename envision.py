import random

def Number_Guessing_Game():
    number = random.randint(1, 100) 
    attempts = 0

    print(": Welcome to the Number Guessing Game :")
    print("I am thinking of a number between 1 and 100.")

    while True:
            guess = int(input("Make a guess: "))
            attempts += 1

            if guess < number:
                print("Too Low ")
            elif guess > number:
                print("Too High")
            else:
                print("Congratulations! You guessed the number in",attempts,"attempts.")
                break 

Number_Guessing_Game()