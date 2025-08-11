from editingmode import run_editing_mode
from trainingmode import run_training_mode
from testingmode import run_testing_mode

def main():
    while True:
        print("\n=== Vocabulary Trainer ===")
        print("1. Editing Mode")
        print("2. Training Mode")
        print("3. Testing Mode")
        print("4. Exit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            print("Welcome to Editing Mode.")
            run_editing_mode()
        elif choice == "2":
            print("Lets go, Training Mode.")
            run_training_mode()
        elif choice == "3":
            print("I hope you ready for Testing Mode.")
            run_testing_mode()
        elif choice == "4":
            print("See you next time, Goodbye!")
            break
        else:
            print("Invalid input.")

if __name__ == "__main__":
    main()
