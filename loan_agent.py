
import os
from pathlib import Path

from dotenv import load_dotenv

from langchain_chroma import Chroma
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.tools import tool
from langchain.agents import create_agent
from langgraph.checkpoint.memory import InMemorySaver

from case_manager import validate_case, calculate_debt_ratio
from predictor import predict_loan_risk

# Locate the project folder
PROJECT_DIR = Path(__file__).resolve().parent

# Load environment variables from the project folder
load_dotenv(PROJECT_DIR / ".env")

# Get API credentials
api_key = os.getenv("api_key")

if not api_key:
    raise ValueError("API key not found. Check your .env file.")

# Configure the embedding model
embedding_model = OpenAIEmbeddings(
    model="Qwen/Qwen3-Embedding-0.6B",
    api_key=api_key,
    base_url="https://qwen-embed.publicaai.com/v1"
)

# Configure the chat model
chatmodel = ChatOpenAI(
    api_key=api_key,
    base_url="https://museglimmer30b.publicaai.com/v1",
    model="meta-models/Muse-Glimmer-30B",
    temperature=0
)

# Locate the Chroma database
chroma_path = PROJECT_DIR / "chroma_store"

# Connect to the existing Chroma database
loanvdb = Chroma(
    collection_name="loans_test",
    embedding_function=embedding_model,
    persist_directory=str(chroma_path)
)

# Create the document retriever
loan_retriever = loanvdb.as_retriever(search_kwargs={"k": 4})


# Create the prompt template
prompt = ChatPromptTemplate.from_template("""
You are an assistant that provides information about Access Bank Salary Advance
and explains this project's loan risk prediction model.

Use only the retrieved context below to answer the user's question.

Instructions:
- Give clear and accurate answers.
- Do not invent loan terms, eligibility requirements or bank decisions.
- If the context does not contain the answer, say so.
- Distinguish between a model's risk prediction and an actual bank lending decision.
- Cite the source of factual information.

Context:
{context}

Question:
{question}

Answer:
""")

# Create the answer chain
chain = prompt | chatmodel | StrOutputParser()


# Format retrieved documents with their source information
def format_docs(docs):
    formatted_docs = []

    for doc in docs:
        source = doc.metadata.get("source", "Unknown source")

        if "page" in doc.metadata:
            citation = f"{source}, page {doc.metadata['page'] + 1}"

        elif "section" in doc.metadata:
            citation = f"{source}, {doc.metadata['section']}"

        else:
            citation = source

        formatted_docs.append(
            f"[{citation}]\n{doc.page_content}"
        )

    return "\n\n".join(formatted_docs)


# Create the document search tool
@tool
def search_loan_documents(question: str) -> str:
    """
    Search the Access Bank Salary Advance FAQ and Loan Guide
    for information about eligibility, terms, fees, repayment
    and loan risk concepts.
    """

    retrieved_docs = loan_retriever.invoke(question)

    context = format_docs(retrieved_docs)

    answer = chain.invoke({
        "context": context,
        "question": question
    })

    return answer


# Create the loan risk prediction tool
@tool
def predict_loan_risk_tool(
    age: int,
    income: float,
    loan_amount: float,
    credit_score: int,
    employment_years: int,
    num_dependants: int
) -> str:
    """
    Predict the loan risk of an applicant using the saved
    machine learning model. Requires all six applicant details.
    """

    # Collect the applicant information
    case = {
        "age": age,
        "income": income,
        "loan_amount": loan_amount,
        "credit_score": credit_score,
        "employment_years": employment_years,
        "num_dependants": num_dependants
    }

    # Validate the information
    errors = validate_case(case)

    if errors:
        return "Invalid loan information: " + "; ".join(errors)

    # Calculate debt ratio
    case["debt_ratio"] = calculate_debt_ratio(
        income,
        loan_amount
    )

    # Run the saved prediction model
    return predict_loan_risk(case)

# Instructions for the AI agent
system_prompt = """
You are an Access Bank Salary Advance assistant.

You have two tools:

1. search_loan_documents:
Use this tool to answer questions about Salary Advance,
eligibility, interest rates, repayment, fees and loan risk concepts.

2. predict_loan_risk_tool:
Use this tool when the user requests a loan risk prediction.

Rules:
- Use the appropriate tool for the user's request.
- Do not invent bank policies or loan terms.
- Do not confuse a model risk prediction with a bank lending decision.
- Explain when information is unavailable.
- Clearly identify which tool you used.
- Never claim that a risk prediction represents loan approval or rejection.
"""

# Create the AI agent
agent = create_agent(
    chatmodel,
    tools=[
        search_loan_documents,
        predict_loan_risk_tool
    ],
    system_prompt=system_prompt,
    checkpointer=InMemorySaver()
)


# Function to send questions to the agent
def ask(question, thread_id="loan-assistant-1"):

    result = agent.invoke(
        {"messages": [("user", question)]},
        config={
            "configurable": {
                "thread_id": thread_id
            }
        }
    )

    messages = result["messages"]

    # Find the latest user message
    start = max(
        i for i, message in enumerate(messages)
        if message.type == "human"
    )

    # Identify the tools used for this question
    tools_used = []

    for message in messages[start:]:
        if message.type == "ai":
            for call in getattr(message, "tool_calls", []):
                tools_used.append(call["name"])

    print("\nTools used:", tools_used if tools_used else "None")
    print("\nAssistant:", messages[-1].content)

    return result