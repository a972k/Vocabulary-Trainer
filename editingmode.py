from Sbucket import load_vocab, save_vocab

# function to add, delete, update, and list words in a vocabulary unit
# add word to a unit and save it
def add_word(unit, word, meaning):
    vocab = load_vocab()
    unit = unit.strip().lower()
    word = word.strip().lower()
    meaning = meaning.strip()
    
    if unit not in vocab:
        vocab[unit] = {}
    
    if word in vocab[unit]:
        print(f"'{word}' already exists in {unit}.")
        return

    vocab[unit][word] = meaning
    save_vocab(vocab)
    print(f"Added '{word}' to {unit}.")

# delete word 
def delete_word(unit, word):
    vocab = load_vocab()
    unit = unit.strip().lower()
    word = word.strip().lower()
    
    # check if the unit and word exist and act accordingly
    if unit in vocab and word in vocab[unit]:
        confirm = input(f"Are you sure you want to delete '{word}' from {unit}? (y/n): ").strip().lower()
        if confirm == 'y':
            del vocab[unit][word]
            save_vocab(vocab)
            print(f"Deleted '{word}' from {unit}.")
    else:
        print(f"'{word}' not found in {unit}.")

# update words and meanings 
def update_word(unit, old_word, new_word, new_meaning):
    vocab = load_vocab()
    unit = unit.strip().lower()
    old_word = old_word.strip().lower()
    new_word = new_word.strip().lower()
    new_meaning = new_meaning.strip()
    
    # check if the unit and old word exist and act accordingly
    if unit in vocab and old_word in vocab[unit]:
        del vocab[unit][old_word]
        vocab[unit][new_word] = new_meaning
        save_vocab(vocab)
        print(f"Updated '{old_word}' to '{new_word}' with new meaning.")
    else:
        print(f"'{old_word}' not found in {unit}.")

# list words in a unit 
def list_words(unit):
    vocab = load_vocab()
    unit = unit.strip().lower() 
    
    if unit in vocab:
        print(f"\nWords in '{unit}':")
        for word, meaning in vocab[unit].items():
            print(f"- {word} ➜ {meaning}")
    else:
        print(f"Unit '{unit}' not found.")

# function to run the editing mode
# prompt the user to choose an action to perform
def run_editing_mode():
    while True:
        print("\nWelcome to EDITING MODE, choose an action:")
        print("1. Add new word")
        print("2. Delete a word")
        print("3. Update a word")
        print("4. List words in a unit")
        print("5. Return to main menu")

        choice = input("Enter your choice (1–5): ").strip()
        
        # handle the user's choice
        if choice == "1":
            unit = input("Unit name: ")
            word = input("English word: ")
            meaning = input("Meaning: ")
            add_word(unit, word, meaning)
        elif choice == "2":
            unit = input("Unit name: ")
            word = input("Word to delete: ")
            delete_word(unit, word)
        elif choice == "3":
            unit = input("Unit name: ")
            old_word = input("Existing word: ")
            new_word = input("New word: ")
            new_meaning = input("New meaning: ")
            update_word(unit, old_word, new_word, new_meaning)
        elif choice == "4":
            unit = input("Unit name: ")
            list_words(unit)
        elif choice == "5":
            break
        else:
            print("Invalid choice.")