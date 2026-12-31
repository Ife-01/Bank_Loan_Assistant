
import streamlit as st
from predictor import predict_loan_risk
from case_manager import validate_case, calculate_debt_ratio
from loan_agent import ask

# Configure the application
st.set_page_config(
    page_title="Loan Assistant",
    page_icon="🏦",
    layout="wide"
)

# Custom banking-style design
st.markdown("""
<style>
    .stApp {
        background-color: #F5F7FA;
    }

    [data-testid="stSidebar"] {
        background-color: #142D4E;
    }

    [data-testid="stSidebar"] * {
        color: white;
    }

    .main-title {
        color: #142D4E;
        font-size: 34px;
        font-weight: 700;
    }

    .subtitle {
        color: #64748B;
        font-size: 16px;
    }

    .welcome-card {
        background-color: white;
        padding: 28px;
        border-radius: 12px;
        border-left: 5px solid #D4A72C;
        margin-top: 20px;
    }

    div.stButton > button {
        background-color: #142D4E;
        color: white;
        border-radius: 8px;
        border: none;
    }

    div.stButton > button:hover {
        background-color: #254B75;
        color: white;
    }
</style>
""", unsafe_allow_html=True)


# Sidebar navigation
st.sidebar.title("ACCESS BANK")
st.sidebar.caption("LOAN ASSISTANT | PROJECT DEMO")

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Home",
        "Loan Risk Assessment",
        "Ask the Assistant",
        "About the Model"
    ]
)


# HOME PAGE
if page == "Home":

    st.markdown(
        '<p class="main-title">Welcome to Loan Assistant</p>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<p class="subtitle">Intelligent loan information and risk assessment</p>',
        unsafe_allow_html=True
    )

    st.markdown("""
    <div class="welcome-card">
        <h3 style="color:#142D4E;">Your Loan Information Assistant</h3>
        <p style="color:#475569;">
            Explore Salary Advance information, assess loan risk
            using a machine learning model, and get answers to
            loan-related questions.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.write("")

    st.subheader("What would you like to do?")

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("### Loan Assessment")
        st.write("Enter applicant information and generate a model-based risk prediction.")

    with col2:
        st.markdown("### AI Assistant")
        st.write("Ask questions about Salary Advance using the loan documents.")

    with col3:
        st.markdown("### Model Information")
        st.write("Understand how the loan risk prediction model works.")

    st.info(
        "This is an educational project demonstration. "
        "It is not an official Access Bank application or lending service."
    )


# LOAN RISK ASSESSMENT PAGE

elif page == "Loan Risk Assessment":

    st.title("Loan Risk Assessment")

    st.write(
        "Enter the applicant's information below "
        "to generate a loan risk prediction."
    )

    st.divider()

    with st.form("loan_assessment_form"):

        st.subheader("Applicant Information")

        col1, col2 = st.columns(2)

        with col1:
            age = st.number_input(
                "Age",
                min_value=1,
                max_value=100,
                value=28
            )

            income = st.number_input(
                "Monthly Income (₦)",
                min_value=0.0,
                value=150000.0,
                step=10000.0
            )

            loan_amount = st.number_input(
                "Requested Loan Amount (₦)",
                min_value=0.0,
                value=600000.0,
                step=10000.0
            )

        with col2:
            credit_score = st.number_input(
                "Credit Score",
                min_value=300,
                max_value=850,
                value=720
            )

            employment_years = st.number_input(
                "Years of Employment",
                min_value=0,
                max_value=100,
                value=4
            )

            num_dependants = st.number_input(
                "Number of Dependants",
                min_value=0,
                max_value=50,
                value=1
            )

        submitted = st.form_submit_button(
            "Generate Risk Prediction",
            use_container_width=True
        )

    if submitted:

        case = {
            "age": int(age),
            "income": income,
            "loan_amount": loan_amount,
            "credit_score": int(credit_score),
            "employment_years": int(employment_years),
            "num_dependants": int(num_dependants)
        }

        errors = validate_case(case)

        if income <= 0 or loan_amount <= 0:
            st.error("Income and loan amount must be greater than zero.")

        elif errors:
            for error in errors:
                st.error(error)

        else:

            case["debt_ratio"] = calculate_debt_ratio(
                income,
                loan_amount
            )

            prediction = predict_loan_risk(case)

            st.divider()

            st.subheader("Prediction Result")

            st.code(prediction)

            st.caption(
                "This is an experimental machine-learning prediction, "
                "not an actual Access Bank lending decision."
            )

    
# AI ASSISTANT PAGE
elif page == "Ask the Assistant":

    st.title("Ask the Loan Assistant")

    st.write(
        "Ask questions about Access Bank Salary Advance, "
        "eligibility, repayment and loan information."
    )

    st.divider()

    question = st.text_input(
        "Enter your question",
        placeholder="e.g. What are the eligibility requirements?"
    )

    if st.button("Submit Question"):

        if question.strip():

            with st.spinner("Searching loan documents and preparing an answer..."):

                try:
                    result = ask(question)
                    answer = result["messages"][-1].content

                    st.subheader("Assistant's Answer")
                    st.write(answer)

                except Exception as e:
                    st.error(f"Something went wrong: {e}")

        else:
            st.warning("Please enter a question.")


# ABOUT THE MODEL PAGE

elif page == "About the Model":

    st.title("About the Loan Risk Model")

    st.write(
        "Learn how the machine learning model evaluates "
        "loan applicant information."
    )

    st.divider()

    st.subheader("Model Overview")

    st.write(
        "This project uses a trained machine learning classification "
        "model to estimate the risk that a loan applicant belongs "
        "to the high-risk category."
    )

    st.subheader("Information Used by the Model")

    st.write("The model uses seven input features:")

    features = [
        "Age",
        "Monthly income",
        "Requested loan amount",
        "Credit score",
        "Years of employment",
        "Number of dependants",
        "Debt ratio"
    ]

    for feature in features:
        st.write(f"• {feature}")

    st.subheader("How the Prediction Works")

    st.write(
        "The model estimates the probability that an applicant "
        "belongs to the high-risk category. This probability is "
        "compared against a classification threshold of 0.4."
    )

    st.write("**Prediction interpretation:**")

    st.write("- LOW RISK: Probability is below 40%.")
    st.write("- HIGH RISK: Probability is 40% or higher.")

    st.subheader("Important Disclaimer")

    st.warning(
        "This is an experimental educational project. "
        "Its predictions are not official Access Bank decisions "
        "and must not be used independently to approve or reject "
        "loan applications."
    )

