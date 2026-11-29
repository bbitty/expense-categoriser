# Imports

from categoriser.data import load_data
from categoriser.model import get_model, train_model, save_model
from categoriser.config import MODEL_FILE, TRAINING_FILE, CONFIDENCE_THRESHOLD
from categoriser.predictions import categorise_file
from categoriser.feedback import collect_corrections, add_corrections



# Main

def main():
    print("\n=== EXPENSE CATEGORISER ===")
    print("-------------------")
    print("1. Categorise Transactions")
    print("2. Process Reviewed Transactions")
    print("3. Exit")
    print("-------------------")
    choice = input("Choose an option: ")

    if choice == "1":
        model = get_model()
        input_filepath = input("Enter file name: ")
        output_filepath = input("Enter output file name: ")

        try:
            categorise_file(model, input_filepath, output_filepath, CONFIDENCE_THRESHOLD)
            print(f"Complete!\nThe output file is: {output_filepath}")
        except FileNotFoundError:
            print("File not found.")
        except ValueError as error:
            print(error)


    elif choice == "2":
        reviewed_filepath = input("Enter reviewed file name: ")

        try:
            corrections = collect_corrections(reviewed_filepath)
            training_df = load_data(TRAINING_FILE)
            updated_df = add_corrections(training_df, corrections)
            updated_df.to_excel(TRAINING_FILE, index=False)
            model = train_model(updated_df)
            save_model(model, MODEL_FILE)
            print("Corrections processed successfully!"
                  " Training data and models have been updated.")

        except FileNotFoundError:
            print("File not found.")
        except ValueError as error:
            print(error)

    elif choice == "3":
        print("Goodbye!")
    else:
        print("Invalid input")


if __name__ == "__main__":
    main()