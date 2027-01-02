# Number Guessing Game

secret_number = 7

guess = int(input("Guess a number (1-10): "))

if guess == secret_number:
    print("Congratulations! Correct Guess.")
elif guess < secret_number:
    print("Too Low! Try Again.")
else:
    print("Too High! Try Again.")

print("Game Over!")
