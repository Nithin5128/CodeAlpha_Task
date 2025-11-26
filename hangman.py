import random
def select_word():
    words = ['APPLE', 'BANANA', 'CHERRY', 'GRAPE', 'LEMON']
    return random.choice(words)
def draw_hangman(errors):
    print("-----")
    print("|   |")
    if errors >= 1:
        print("O   |")
    else:
        print("    |")
    if errors == 2:
        print("|   |")
    elif errors == 3:
        print("/|  |")
    elif errors >= 4:
        print("/|\\ |")
    else:
        print("    |")
    if errors == 5:
        print("/   |")
    elif errors >= 6:
        print("/ \\ |")
    else:
        print("    |")
    print("---")
    print()
def display_word(word, guessed_letters):
    output = ""
    for letter in word:
        if letter in guessed_letters:
            output += letter + " "
        else:
            output += "_ "
    return output
def play_hangman():
    print("--- Welcome to Simple Hangman! ---")
    word_to_guess = select_word()
    guessed_letters = set()
    incorrect_guesses = 0
    max_errors = 6
    while incorrect_guesses < max_errors:
        draw_hangman(incorrect_guesses)
        current_display = display_word(word_to_guess, guessed_letters)
        print("Word: " + current_display)
        print("Guesses Left: " + str(max_errors - incorrect_guesses))
        print("Guessed Letters: " + ", ".join(sorted(guessed_letters)))
        print("-" * 20)
        guess = input("Enter a letter: ").strip().upper()
        if not guess.isalpha() or len(guess) != 1:
            print("Please enter only one letter.")
            continue
        if guess in guessed_letters:
            print(f"You already tried '{guess}'.")
            continue
        guessed_letters.add(guess)
        if guess in word_to_guess:
            print(f"Yes! '{guess}' is correct.")
        else:
            incorrect_guesses += 1
            print(f"No! '{guess}' is wrong.")
        is_winner = True
        for letter in word_to_guess:
            if letter not in guessed_letters:
                is_winner = False
                break
        if is_winner:
            print("\n*** YOU WIN! ***")
            print(f"The word was: {word_to_guess}")
            draw_hangman(incorrect_guesses)
            print("Word: " + word_to_guess)
            break
    else:
        print("\n*** GAME OVER! ***")
        draw_hangman(incorrect_guesses)
        print(f"You ran out of guesses. The word was: {word_to_guess}")
if __name__ == "__main__":
    play_hangman()