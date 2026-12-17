from fastapi.responses import PlainTextResponse
import pandas as pd
import joblib

from fastapi import FastAPI
from pydantic import BaseModel
from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# 1. Load dataset
data = pd.read_csv("loan_approval_cleaned.csv")

# Remove ID column if present
data = data.drop(columns=["Loan_ID"], errors="ignore")

# Separate inputs and target
X = data.drop(columns=["Loan_Status"])
y = data["Loan_Status"].astype(str).str.strip()

# 2. Identify column types
categorical_cols = [
    "Gender", "Married", "Dependents",
    "Education", "Self_Employed", "Property_Area"
]

numeric_cols = [
    "ApplicantIncome", "CoapplicantIncome",
    "LoanAmount", "Loan_Amount_Term", "Credit_History"
]

# 3. Preprocessing
numeric_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="median"))
])

categorical_pipeline = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer([
    ("num", numeric_pipeline, numeric_cols),
    ("cat", categorical_pipeline, categorical_cols)
])

# 4. Random Forest model
model = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=100,
        random_state=42
    ))
])

# 5. Evaluate on a test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

model.fit(X_train, y_train)
predictions = model.predict(X_test)

print("Test Accuracy:", accuracy_score(y_test, predictions))
print(classification_report(y_test, predictions))

# 6. Train final model on all available data
model.fit(X, y)

# Save model
joblib.dump(model, "loan_model.pkl")
print("Model saved successfully!")

# 7. Create API
app = FastAPI(title="Loan Approval Prediction API")
from fastapi import Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse

@app.exception_handler(RequestValidationError)
async def validation_exception_handler(request: Request, exc: RequestValidationError):
    print("422 DETAIL:", exc.errors())
    print("RAW BODY:", await request.body())
    return JSONResponse(status_code=422, content={"detail": exc.errors()})

class LoanApplication(BaseModel):
    Gender: str
    Married: str
    Dependents: str
    Education: str
    Self_Employed: str
    ApplicantIncome: float
    CoapplicantIncome: float
    LoanAmount: float
    Loan_Amount_Term: float
    Credit_History: float
    Property_Area: str

@app.get("/")
def home():
    return {"message": "Loan Approval API is running"}

@app.post("/predict", response_class=PlainTextResponse)
def predict(application: LoanApplication):
    input_data = pd.DataFrame([application.model_dump()])
    prediction = model.predict(input_data)[0]
    return str(prediction)
