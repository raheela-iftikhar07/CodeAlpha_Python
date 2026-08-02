import random

def play_hangman():
    # 5 predefined words list
    words = ["python", "coding", "developer", "intern", "program"]
    
    # Randomly select one word from the list
    word = random.choice(words)
    
    # Track guessed letters
    guessed_letters = []
    
    # Limit incorrect guesses to 6
    incorrect_guesses = 0
    max_incorrect = 6
    
    print("Welcome to the Hangman Game! ")
    print("Guess the word, one letter at a time.")
    
    while incorrect_guesses < max_incorrect:
        # Display the word with underscores for unguessed letters
        display_word = ""
        for letter in word:
            if letter in guessed_letters:
                display_word += letter + " "
            else:
                display_word += "_ "
        
        print("\nWord:", display_word.strip())
        print(f"Incorrect guesses left: {max_incorrect - incorrect_guesses}")
        
        # Check if the player has won
        if "_" not in display_word:
            print(f"\nCongratulations! You guessed the word correctly: {word}")
            return
            
        # Get user input
        guess = input("Enter a letter: ").lower()
        
        # Validate input
        if len(guess) != 1 or not guess.isalpha():
            print("Please enter a single valid alphabet letter.")
            continue
            
        if guess in guessed_letters:
            print("You have already guessed that letter. Try a different one.")
            continue
            
        guessed_letters.append(guess)
        
        # Check if the guessed letter is in the word
        if guess in word:
            print(f"Good job! '{guess}' is in the word.")
        else:
            incorrect_guesses += 1
            print(f"Wrong guess! '{guess}' is not in the word.")
            
    # If the player runs out of guesses
    print(f"\nGame Over! You ran out of incorrect guesses. The correct word was: {word}")

if __name__ == "__main__":
    play_hangman()