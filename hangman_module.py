#import random

def play_hangman(word_list, total_guesses=10):
    """
    This function runs the Hangman game logic.
    """
    #random_word = random.choice(word_list)
    random_word=word_list
    guesses = total_guesses
    display = ["*"] * len(random_word)

    print(f"Welcome to Hangman! The word has {len(random_word)} letters.")
    
    while guesses > 0:
        user = input("Please guess a letter: ").lower()
        
        if user in random_word:
            for i in range(len(random_word)):
                if random_word[i] == user:
                    display[i] = user
            
            current_view = "".join(display)
            print(f"GOOD GUESS: {current_view}")

            if "*" not in display:
                print("Congratulations! You won!")
                return True # Signal a win
        else:
            guesses -= 1
            print(f"Wrong! You have {guesses} chances left.")
            
    print(f"You failed! The word was: {random_word}")
    return False # Signal a loss




