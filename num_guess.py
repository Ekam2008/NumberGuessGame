# Define the secret number
scr_num = 6  

# Loop for 3 attempts
for i in range(3):
    # Get user's guess
    guess_num = int(input("Guess the number (1-9): "))

    # Check if the guess is correct
    if guess_num == scr_num:
        print("Bingo!")
        break  # Exit the loop when the correct guess is made
    elif guess_num < scr_num:
        print("Too low! Try Again")
    else:
        print("Too high! Try Again")
else:
    # Message when all attempts are used up
    print("You ran out of attempts!")