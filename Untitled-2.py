def simple_game():
    the_num = 34
    print("Guess the number between 1 and 100")
    for i in range(3):
        try:
            user_guess = int(input("Input your guess: "))
        except ValueError:
            print("Invalid input. Please enter a number.")
            continue
        if user_guess == the_num:
            print("Congratulations! You guessed the number.")
            return
        else:
            print(f"Wrong guess {user_guess}. Try again.")
    print("You're out of the game - boooo!")





