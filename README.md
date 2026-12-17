# Loan Approval Prediction System

An ML-based loan approval prediction system built using Python, Scikit-learn, FastAPI, and Mendix.

## Project Overview
This project predicts whether a loan application is likely to be approved (Y) or rejected (N) based on applicant details such as income, credit history, education, and property area.

## Technologies Used
- Python
- Pandas
- Scikit-learn
- FastAPI
- Mendix
- Altair AI Studio (RapidMiner)

## Machine Learning
Three classification algorithms were evaluated using Altair AI Studio:
- Logistic Regression
- Decision Tree
- Random Forest

Random Forest achieved the best overall performance based on accuracy, recall, and F1-score in the RapidMiner evaluation.

## Dataset
The dataset contains 614 loan application records with applicant and financial details.

Target variable: `Loan_Status`
- `Y` – Loan approved
- `N` – Loan rejected

## FastAPI Setup

1. Clone this repository:
   ```bash
   git clone https://github.com/mahathi-cod/loan-approval-prediction.git
   cd loan-approval-prediction
   ```

2. Install dependencies:
   ```bash
   pip install pandas scikit-learn fastapi uvicorn joblib
   ```

3. Start the API:
   ```bash
   uvicorn main:app --reload
   ```

4. Open the API documentation:
   http://127.0.0.1:8000/docs

## Mendix Integration
A Mendix application provides a form to enter applicant details. It sends the information to the FastAPI prediction endpoint and displays the predicted loan status.

## Project Structure
- `main.py` – FastAPI application and ML pipeline
- `loan_approval_cleaned.csv` – Cleaned dataset
- `loan_model.pkl` – Trained machine learning model
- `.gitignore` – Files excluded from Git tracking

## Note
The FastAPI model is trained separately using the cleaned dataset for application integration. Its evaluation results may differ from the RapidMiner model results.

## Author
Mahathi
