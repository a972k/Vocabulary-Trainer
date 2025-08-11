from Sbucket import load_vocab

# function to get a unit choice from the user
def get_unit_choice(vocab):
    units = [unit for unit in vocab.keys() if not unit.startswith("_")]
    if not units:
        print("No units available.")
        return None

    # print available units
    print("\nAvailable units:")
    for i, unit in enumerate(units, 1):
        print(f"{i}. {unit}")
    
    # get user input for unit choice
    choice = input("Choose a unit by number: ").strip()
    if choice.isdigit() and 1 <= int(choice) <= len(units):
        return units[int(choice) - 1]
    else:
        print("Invalid selection.")
        return None

# function to run the test 
def run_testing_mode():
    vocab = load_vocab()
    unit = get_unit_choice(vocab)
    if not unit or unit not in vocab:
        return

    print(f"\nTesting: {unit}")
    correct = 0
    incorrect_answers = []

    # for loop through the words in the selected unit and run test and keep score 
    for word, meaning in vocab[unit].items():
        print(f"\nWhat is the meaning of: {word}?")
        answer = input("Your answer: ").strip().lower()

        if answer == meaning.strip().lower():
            print("Correct! ✅")
            correct += 1
        else:
            print(f"Wrong. ❌ Correct answer: {meaning}")
            incorrect_answers.append((word, meaning))

    # calculate the score
    total = len(vocab[unit])
    score = (correct / total) * 100 if total > 0 else 0

    # print the summary
    print("\nTest summary")
    print("----------------")
    print(f"Total questions: {total}")
    print(f"Correct answers: {correct}")
    print(f"Score: {score:.2f}%")
    
    # print incorrect answers if any
    if incorrect_answers:
        print("\nAnswered wrong:")
        for word, meaning in incorrect_answers:
            print(f"- {word} ➜ {meaning}")
    else:
        print("\nYou nailed them all. 🎉")