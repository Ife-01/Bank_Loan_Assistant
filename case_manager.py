# Calculating debt_ratio

def calculate_debt_ratio(income, loan_amount):
    debt_ratio = loan_amount/  (12 * income)
    return round(debt_ratio, 3)



# VALIDATING LOAN CASE INFORMATION

def validate_case(case):

    errors = []
# Validating age
    if not isinstance(case["age"], int) or case["age"] <= 0:
        errors.append("Age must be a whole number")

# Validating income 
    if case["income"] <= 0:
        errors.append("Income must be positive")

# Validate loan amount 
    if case["loan_amount"] <= 0:
        errors.append("Loan must be positive")

# Validate credit score 
    if not isinstance(case["credit_score"], int) or case["credit_score"] < 300 or case["credit_score"] > 850:
        errors.append("Credit score must be a whole number between 300 and 850")

# Validate employment years
    if not isinstance(case["employment_years"], int) or case["employment_years"] < 0:
        errors.append("Employment years must be a whole number")

    elif case["employment_years"] > case["age"]:
        errors.append("Employment years cannot exceed age")

# Validate number of dependendants
    if not isinstance(case["num_dependants"], int) or case["num_dependants"] < 0:
        errors.append("Dependants must be a whole number")

    return errors

###

def get_number_input(prompt, number_type=float, minimum=None):
    while True:
        user_input = input(prompt).strip()

        # Allow the user to cancel case entry
        if user_input.lower() == "cancel":
            return None

        # Remove commas from numbers
        user_input = user_input.replace(",", "")

        try:
            value = number_type(user_input)
        except ValueError:
            print("Invalid input. Please enter a valid number.")
            continue

        # Check that the number meets the minimum requirement
        if minimum is not None and value < minimum:
            print(f"Please enter a number greater than or equal to {minimum}.")
            continue

        return value


# COLLECTING CASE INFORMATION
def collect_case_info():

    print("\nPlease enter your information:")
    print("Type 'cancel' at any prompt to cancel case entry.")

    case = {}

    case["age"] = get_number_input(
        "Enter age: ", int, minimum=1
    )
    if case["age"] is None:
        print("Case entry cancelled.")
        return None

    case["income"] = get_number_input(
        "Enter monthly income: ", float, minimum=0.01
    )
    if case["income"] is None:
        print("Case entry cancelled.")
        return None

    case["loan_amount"] = get_number_input(
        "Enter loan amount: ", float, minimum=0.01
    )
    if case["loan_amount"] is None:
        print("Case entry cancelled.")
        return None

    case["credit_score"] = get_number_input(
        "Enter credit score: ", int, minimum=300
    )
    if case["credit_score"] is None:
        print("Case entry cancelled.")
        return None

    case["employment_years"] = get_number_input(
        "Enter employment years: ", int, minimum=0
    )
    if case["employment_years"] is None:
        print("Case entry cancelled.")
        return None

    case["num_dependants"] = get_number_input(
        "Enter number of dependants: ", int, minimum=0
    )
    if case["num_dependants"] is None:
        print("Case entry cancelled.")
        return None

    errors = validate_case(case)

    if errors:
        print("\nErrors found in the case information:")
        for error in errors:
            print(f"- {error}")
        print("Please try entering the case again.")
        return None

    case["debt_ratio"] = calculate_debt_ratio(
        case["income"], case["loan_amount"]
    )

    print("\nCase information collected successfully.")

    return case



# CREATING DISPLAY AND CLEAR FUNCTIONS
# defining a function to display the current loan case information
def display_case_info(case):

    if case is None:
        print("No loan case information is available.")
        return
    
    print("\n========== CURRENT LOAN CASE ==========")

    for field, value in case.items():
        print(f"{field}: {value}")

    print("=======================================")


# Defining a function to clear the current loan case information
def clear_case_info():
    print("Loan case information cleared.")
    return None