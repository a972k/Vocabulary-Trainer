
import json
import boto3
from botocore.exceptions import NoCredentialsError

# Update with your S3 bucket and key
BUCKET_NAME = 'your-bucket-name'
VOCAB_KEY = 'vocab.json'

s3 = boto3.client('s3')

def load_vocab():
    try:
        obj = s3.get_object(Bucket=BUCKET_NAME, Key=VOCAB_KEY)
        vocab = json.loads(obj['Body'].read().decode('utf-8'))
        return vocab
    except s3.exceptions.NoSuchKey:
        return {}
    except NoCredentialsError:
        print("AWS credentials not configured.")
        return {}

def save_vocab(vocab):
    try:
        vocab_str = json.dumps(vocab, indent=2, ensure_ascii=False)
        s3.put_object(Bucket=BUCKET_NAME, Key=VOCAB_KEY, Body=vocab_str.encode('utf-8'))
    except NoCredentialsError:
        print("AWS credentials not configured.")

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

def delete_word(unit, word):
    vocab = load_vocab()
    unit = unit.strip().lower()
    word = word.strip().lower()

    if unit in vocab and word in vocab[unit]:
        confirm = input(f"Are you sure you want to delete '{word}' from {unit}? (y/n): ")
        if confirm.lower() == 'y':
            del vocab[unit][word]
            save_vocab(vocab)
            print(f"Deleted '{word}' from {unit}.")
    else:
        print(f"'{word}' not found in {unit}.")

def update_word(unit, old_word, new_word, new_meaning):
    vocab = load_vocab()
    unit = unit.strip().lower()
    old_word = old_word.strip().lower()
    new_word = new_word.strip().lower()
    new_meaning = new_meaning.strip()

    if unit in vocab and old_word in vocab[unit]:
        del vocab[unit][old_word]
        vocab[unit][new_word] = new_meaning
        save_vocab(vocab)
        print(f"Updated '{old_word}' to '{new_word}' with new meaning.")
    else:
        print(f"'{old_word}' not found in {unit}.")

def list_words(unit):
    vocab = load_vocab()
    unit = unit.strip().lower()

    if unit in vocab:
        print(f"Words in {unit}:")
        for word, meaning in vocab[unit].items():
            print(f"{word} ➜ {meaning}")
    else:
        print(f"Unit '{unit}' not found.")

def run_editing_mode():
    while True:
        print("\n--- Editing Mode ---")
        print("1. Add new word")
        print("2. Delete a word")
        print("3. Update a word")
        print("4. List words in a unit")
        print("5. Return to main menu")

        choice = input("Enter your choice (1–5): ").strip()

        if choice == "1":
            unit = input("Enter unit name (e.g., unit_1): ")
            word = input("Enter English word: ")
            meaning = input("Enter meaning (Hebrew/Arabic): ")
            add_word(unit, word, meaning)

        elif choice == "2":
            unit = input("Enter unit name: ")
            word = input("Enter word to delete: ")
            delete_word(unit, word)

        elif choice == "3":
            unit = input("Enter unit name: ")
            old_word = input("Enter the word to update: ")
            new_word = input("Enter the new word: ")
            new_meaning = input("Enter new meaning: ")
            update_word(unit, old_word, new_word, new_meaning)

        elif choice == "4":
            unit = input("Enter unit name to list words: ")
            list_words(unit)

        elif choice == "5":
            print("Returning to main menu...")
            break
        else:
            print("Invalid choice. Please try again.")
