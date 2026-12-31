
from case_manager import (
    collect_case_info,
    display_case_info,
    clear_case_info
)

from loan_agent import ask


current_case = None


# Creating the welcome message
def welcome():

    print("=" * 45)
    print("         ACCESS BANK LOAN ASSISTANT")
    print("=" * 45)

    print("\nWelcome! How can I help you")


# Creating the help function
def show_help():

    print("\nAvailable commands:")
    print("enter   - Enter a new loan case")
    print("replace - Replace the current loan case")
    print("show    - Display current loan case")
    print("predict - Predict loan risk")
    print("chat    - Ask questions about Salary Advance or loan risk")
    print("clear   - Clear current loan case")
    print("help    - Display available commands")
    print("exit    - Exit the assistant")


# Creating the main function
def main():

    global current_case

    welcome()

    while True:

        command = input(
            "\nWhat would you like to do? "
            "(Type 'help' to see available commands): "
        ).strip().lower()

        if command == "help":

            show_help()

        elif command == "enter":

            new_case = collect_case_info()

            if new_case is not None:
                current_case = new_case

        elif command == "replace":

            new_case = collect_case_info()

            if new_case is not None:
                current_case = new_case

        elif command == "show":

            display_case_info(current_case)

        elif command == "predict":

            if current_case is None:
                print("Please enter a loan case first.")

            else:

                question = (
                    "Predict the loan risk for an applicant with "
                    f"age {current_case['age']}, "
                    f"monthly income {current_case['income']}, "
                    f"loan amount {current_case['loan_amount']}, "
                    f"credit score {current_case['credit_score']}, "
                    f"employment years {current_case['employment_years']}, "
                    f"and {current_case['num_dependants']} dependants."
                )

                try:
                    ask(question)

                except Exception as e:
                    print(
                        f"Sorry, the prediction service encountered an error: {e}"
                    )

        elif command == "chat":

            question = input(
                "\nWhat would you like to know? "
                "(Type 'back' to return to the main menu): "
            ).strip()

            if question.lower() == "back":
                print("Returning to the main menu")

            elif question:

                try:
                    ask(question)

                except Exception as e:
                    print(
                        f"Sorry, the assistant encountered an error: {e}"
                    )

            else:
                print("Please enter a question.")

        elif command == "clear":

            current_case = clear_case_info()

        elif command == "exit":

            print("Thank you for using Access Bank Loan Assistant!")
            break

        else:

            print("Invalid command. Type 'help' to see available commands.")


if __name__ == "__main__":
    main()
