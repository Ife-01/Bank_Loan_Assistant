from predictor import predict_loan_risk
from case_manager import calculate_debt_ratio

case = {
    "age": 28,
    "income": 150000,
    "loan_amount": 600000,
    "credit_score": 720,
    "employment_years": 4,
    "num_dependants": 1
}

case["debt_ratio"] = calculate_debt_ratio(
    case["income"],
    case["loan_amount"]
)

print(predict_loan_risk(case))