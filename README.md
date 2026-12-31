# Access Bank Loan Assistant

An AI-powered loan information and risk assessment application built with Python, LangChain, Retrieval-Augmented Generation (RAG), and machine learning.

## Project Overview

The Access Bank Loan Assistant combines two capabilities:

Loan Information Assistant: Answers questions using a retrieval system connected to loan-related documents, providing relevant source references.

Loan Risk Assessment: Uses a trained machine learning classifier to estimate an applicant's loan risk based on provided financial and demographic information.

An AI agent selects the appropriate tool depending on the user's request.


## Features

* Document-based question answering using RAG.

* Vector search with ChromaDB.

* AI agent with tool selection using LangChain.

* Machine learning-based loan risk prediction.

* Loan case validation and management.

* Terminal-based interface.

* Banking-style web interface built with Streamlit.

  

## Technologies

Python

Pandas

Scikit-learn

LangChain

LangGraph

ChromaDB

Streamlit

Joblib


## Running the Application

Clone the repository:

git clone YOUR_REPOSITORY_URL
cd access-bank-loan-assistant

Create and activate a virtual environment:

python -m venv .venv
source .venv/bin/activate

Install the required dependencies:

pip install -r requirements.txt

Configure your API credentials using .env.example as a template.

Run the Streamlit application:

python -m streamlit run app.py

Important Note

The risk prediction is an experimental machine learning output. It is not an official Access Bank credit decision and should not be interpreted as loan approval or rejection.

Project Status

Developed as a data science and AI portfolio project.
