import time
import random
from Sbucket import load_vocab, save_vocab

# define the number of times a word should be repeated
REPEAT_COUNT = 7

# function to get a unit choice from the user
def get_unit_choice(vocab):
    units = [unit for unit in vocab if not unit.startswith("_")]
    if not units:
        print("No units available.")
        return None

    # print available units
    print("\nAvailable units:")
    for i, unit in enumerate(units, 1):
        print(f"{i}. {unit}")
    
    # get user input for unit choice and check if valid
    choice = input("Choose a unit by number: ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(units):
        return units[int(choice) - 1]
    else:
        print("Invalid selection.")
        return None

# function to get a range of words from the user    
def get_word_range(unit_words):
    words = list(unit_words.keys())
    if not words:
        print("No words in this unit.")
        return []
    # choose type of practice mode
    print("\nChoose practice mode:")
    print("1. Full unit")
    print("2. Practice a range")

    mode = input("Enter 1 or 2: ").strip()

    # utilize the mode chosen by the user
    # if user chooses full unit, return all words
    if mode == "1":
        return words
    # choose a range of words
    elif mode == "2":  
        print(f"Available words: {words}")
        start = input("Start word: ").strip().lower()
        end = input("End word: ").strip().lower()

        # check if start and end words are valid and in the correct order
        if start in words and end in words:
            start_idx = words.index(start)
            end_idx = words.index(end)
            if start_idx <= end_idx:
                return words[start_idx:end_idx+1]
            else:
                print("Start word must come before end word.")
        else:
            print("Invalid range.")
        return []
    else:
        print("Invalid choice.")
        return []

# function to run the training
def run_training_mode():
    vocab = load_vocab()
    repeat_data = vocab.get("_repeat_data", {})  # use hidden key to track repetition counts

    # if get the unit choice from the user
    unit = get_unit_choice(vocab)
    if not unit or unit not in vocab:
        return

    # if get the range of words to practice
    word_keys = get_word_range(vocab[unit])
    if not word_keys:
        return

    # create training session and count repeat for each word 
    practice_words = []
    for word in word_keys:
        count = repeat_data.get(unit, {}).get(word, 0)
        remaining = REPEAT_COUNT - count
        if remaining > 0:
            practice_words.extend([word] * remaining)

    if not practice_words:
        print("All words in the selected range have been practiced 7 times.")
        return

    random.shuffle(practice_words) # choose random words for practice

    # start the training session
    print(f"\nTraining {len(practice_words)} words in unit '{unit}'")
    print("-------------------------")
    for word in practice_words:
        print(f"\nWord: {word}")
        time.sleep(3)  # appear after 3 seconds
        print(f"Meaning: {vocab[unit][word]}")

        # Update repeat count
        if unit not in repeat_data:
            repeat_data[unit] = {}
        repeat_data[unit][word] = repeat_data[unit].get(word, 0) + 1

    # Save updated repeat counts back to the vocab dictionary
    vocab["_repeat_data"] = repeat_data
    save_vocab(vocab)
    print("\nTraining complete. Progress saved.")