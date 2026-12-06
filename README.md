---
title: Loan Approval Prediction API
emoji: 🏦
colorFrom: blue
colorTo: green
sdk: docker
app_port: 7860
---

# Loan Approval Prediction Using Machine Learning

## 1. Project Overview

The Loan Approval Prediction project is an end-to-end machine learning application that predicts whether a loan application will be **Approved (1)** or **Rejected (0)** based on applicant financial and demographic information.

The project uses multiple machine learning classification algorithms to identify the best-performing model. The selected Gradient Boosting model is integrated with a FastAPI application to provide predictions through a REST API.

The application is containerized using Docker and configured for deployment on Hugging Face Spaces.

## 2. Project Objectives

- Understand and analyze loan application data.
- Perform data preprocessing and cleaning.
- Apply feature engineering techniques.
- Train multiple machine learning classification algorithms.
- Evaluate and compare model performance.
- Select and validate the best-performing model.
- Develop a prediction system using the trained model.
- Build a REST API using FastAPI.
- Deploy the application using Docker and Hugging Face Spaces.

## 3. Technologies and Tools Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning algorithms |
| SciPy | Scientific computing |
| Joblib | Model saving and loading |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| FastAPI | REST API development |
| Uvicorn | ASGI server |
| Pydantic | API input validation |
| Docker | Application containerization |
| Hugging Face Spaces | Cloud deployment |
| Jupyter Notebook | Dataset understanding and EDA |
| VS Code | Development environment |

## 4. Dataset Information

The project uses a loan approval dataset containing 4,269 records and 13 columns.

**Dataset details:**

- Total records: 4,269
- Total columns: 13
- Identifier column: `loan_id`
- Input features: 11
- Target column: `loan_status`

### 4.1 Numerical Features

1. `no_of_dependents`
2. `income_annum`
3. `loan_amount`
4. `loan_term`
5. `cibil_score`
6. `residential_assets_value`
7. `commercial_assets_value`
8. `luxury_assets_value`
9. `bank_asset_value`

### 4.2 Categorical Features

1. `education`
2. `self_employed`

### 4.3 Target Variable

The target variable is `loan_status`.

| Loan Status | Encoded Value |
|---|---:|
| Approved | 1 |
| Rejected | 0 |

## 5. Project Workflow

The project follows these development phases:

1. Dataset Understanding
2. Exploratory Data Analysis (EDA)
3. Data Preprocessing
4. Feature Engineering
5. Model Training
6. Model Evaluation
7. Best Model Selection
8. Model Validation
9. Prediction System Development
10. FastAPI Development
11. Docker Configuration
12. Cloud Deployment

## 6. Data Preprocessing

The following preprocessing operations are performed:

- Removed the unnecessary `loan_id` identifier column.
- Removed leading and trailing whitespace from categorical and target values.
- Converted target labels into numerical values.
- Separated input features and target variable.
- Split the dataset into training and testing sets.
- Applied stratified sampling to maintain target class proportions.

**Dataset splitting:**

| Dataset | Percentage | Records |
|---|---:|---:|
| Training | 80% | 3,415 |
| Testing | 20% | 854 |
| Total | 100% | 4,269 |

## 7. Feature Engineering

Feature engineering is performed using Scikit-learn's `ColumnTransformer`.

### Numerical Transformation

- StandardScaler is used to standardize numerical features.

### Categorical Transformation

- OneHotEncoder is used to convert categorical features into numerical representations.
- `handle_unknown="ignore"` is used to handle previously unseen categories.

The fitted preprocessing object is saved as:

`saved_models/preprocessor.pkl`

The transformed dataset contains 13 features.

## 8. Machine Learning Algorithms

Six classification algorithms were trained and evaluated.

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier
4. Support Vector Machine (SVM)
5. K-Nearest Neighbors (KNN)
6. Gradient Boosting Classifier

## 9. Model Evaluation

The trained models were evaluated using the following metrics:

- Accuracy
- Precision
- Recall
- F1-score

### 9.1 Model Comparison Results

| Model | Accuracy |
|---|---:|
| Gradient Boosting | 98.24% |
| Random Forest | 98.13% |
| Decision Tree | 97.89% |
| SVM | 94.61% |
| Logistic Regression | 91.45% |
| KNN | 89.58% |

### 9.2 Best Model Selection

The Gradient Boosting Classifier was selected as the best-performing model based on its evaluation results.

**Model performance:**

- Model: Gradient Boosting Classifier
- Test Accuracy: 98.24%
- Test F1-score: 0.9859
- 5-Fold Cross-Validation F1-score: 0.9819

The cross-validation score represents the average F1-score across five folds on the training data.

The trained model is saved as:

`saved_models/best_model.pkl`

*Note: These are experimental dataset results and do not guarantee real-world loan approval accuracy.*

## 10. Model Validation

Model validation is performed to evaluate the selected model's performance.

The validation process includes:

- 5-Fold Cross-Validation
- Confusion Matrix
- Classification Report
- Precision
- Recall
- F1-score

The average cross-validation F1-score obtained was approximately 0.9819.

Validation results are stored in:

`reports/model_results/`

## 11. Prediction System

A prediction module is developed to accept new loan application information and generate a prediction.

The prediction system uses:

- Saved Gradient Boosting model
- Saved preprocessing object
- Applicant input features

The prediction module is available at:

`src/models/predict.py`

The prediction output is:

- Approved
- Rejected

## 12. FastAPI Development

FastAPI is used to expose the trained machine learning model through REST API endpoints.

The API application is available at:

`api/app.py`

### 12.1 API Endpoints

| HTTP Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API home and status |
| GET | `/health` | Check API health |
| POST | `/predict` | Predict loan approval status |

### 12.2 Prediction Input

The prediction endpoint accepts 11 input features:

- no_of_dependents
- education
- self_employed
- income_annum
- loan_amount
- loan_term
- cibil_score
- residential_assets_value
- commercial_assets_value
- luxury_assets_value
- bank_asset_value

Pydantic is used to validate incoming application data.

### 12.3 Example JSON Request

```json
{
  "no_of_dependents": 2,
  "education": "Graduate",
  "self_employed": "No",
  "income_annum": 5000000,
  "loan_amount": 15000000,
  "loan_term": 10,
  "cibil_score": 750,
  "residential_assets_value": 5000000,
  "commercial_assets_value": 3000000,
  "luxury_assets_value": 7000000,
  "bank_asset_value": 2000000
}
```

### 12.4 Example JSON Response

```json
{
  "prediction": "Approved",
  "prediction_value": 1,
  "status": "success"
}
```

The actual prediction depends on the input features and trained model.

## 13. Docker Configuration

Docker is used to package the FastAPI application and its dependencies into a container.

The Dockerfile defines:

- Python base image.
- Working directory.
- Dependency installation.
- Project file copying.
- Application startup command.

The application runs on port `7860` for Hugging Face Spaces.

Docker configuration is available in the root directory:

`Dockerfile`

## 14. Hugging Face Deployment

The application is configured for deployment using Hugging Face Docker Spaces.

The Space configuration is included in the YAML metadata at the beginning of this README.

**Deployment technology:**

- Platform: Hugging Face Spaces
- SDK: Docker
- Application framework: FastAPI
- ASGI server: Uvicorn
- Application port: 7860

The deployed application exposes the REST API without requiring a separate frontend.

After deployment, the API documentation can be accessed through:

`https://YOUR-SPACE-SUBDOMAIN.hf.space/docs`

Replace the example domain with your actual Space URL.

## 15. Project Directory Structure

```text
Loan_Approval_Prediction/
│
├── api/
│   ├── __init__.py
│   └── app.py
│
├── dataset/
│   ├── loan_approval_dataset.csv
│   └── processed/
│       ├── train.csv
│       └── test.csv
│
├── notebooks/
│   ├── 01_dataset_understanding.ipynb
│   ├── 02_exploratory_data_analysis.ipynb
│   └── 03_model_experiments.ipynb
│
├── src/
│   ├── data/
│   │   ├── __init__.py
│   │   └── data_loader.py
│   │
│   ├── preprocessing/
│   │   ├── __init__.py
│   │   └── preprocess.py
│   │
│   ├── features/
│   │   ├── __init__.py
│   │   └── feature_engineering.py
│   │
│   ├── models/
│   │   ├── __init__.py
│   │   ├── train.py
│   │   ├── select_best_model.py
│   │   └── predict.py
│   │
│   └── evaluation/
│       ├── __init__.py
│       ├── evaluate.py
│       └── validation.py
│
├── saved_models/
│   ├── preprocessor.pkl
│   ├── trained_models.pkl
│   └── best_model.pkl
│
├── reports/
│   ├── figures/
│   └── model_results/
│
├── config.py
├── main.py
├── test_prediction.py
├── requirements.txt
├── Dockerfile
├── README.md
└── .gitignore
```

## 16. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Navigate to the Project Directory

```bash
cd Loan_Approval_Prediction
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

Windows PowerShell:

```powershell
venv\Scripts\activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

## 17. Running the Project Locally

### 17.1 Run the Machine Learning Pipeline

```bash
python main.py
```

This executes dataset loading, preprocessing, feature engineering, model training, evaluation, best model selection, and validation.

### 17.2 Test the Prediction Module

```bash
python test_prediction.py
```

### 17.3 Start the FastAPI Server

```bash
python -m uvicorn api.app:app --reload
```

The local API address is:

`http://127.0.0.1:8000`

### 17.4 Access API Documentation

Open the following URL:

`http://127.0.0.1:8000/docs`

Swagger UI allows users to test the prediction endpoint by submitting loan application details.

## 18. Testing and Verification

The application has been tested for:

- Successful dependency installation.
- Standalone model prediction.
- FastAPI server startup.
- API health check.
- Swagger documentation access.
- Successful loan prediction requests.
- Invalid education input validation.
- Invalid CIBIL score validation.
- Direct API testing through PowerShell.

## 19. Limitations

- The model is trained using a limited dataset of 4,269 records.
- Model performance may vary on different datasets.
- The predictions depend on the quality and distribution of input data.
- The application is developed for educational and demonstration purposes.
- Predictions should not be considered actual financial approval decisions.

## 20. Future Enhancements

- Experiment with additional machine learning algorithms.
- Perform hyperparameter optimization.
- Improve model interpretability.
- Add more comprehensive API monitoring.
- Implement automated model retraining.
- Explore additional real-world loan datasets.

## 21. Conclusion

The Loan Approval Prediction project demonstrates an end-to-end machine learning workflow, from dataset understanding and preprocessing to model training, evaluation, validation, and deployment.

The Gradient Boosting Classifier achieved the best performance among the evaluated algorithms. FastAPI provides a REST API for accessing the trained model, while Docker and Hugging Face Spaces provide the deployment environment.

The project demonstrates the practical integration of machine learning, Python development, API engineering, and cloud deployment.

## 22. Author

**Project:** Loan Approval Prediction Using Machine Learning

**Domain:** Machine Learning / Data Science

**Programming Language:** Python

**Deployment:** FastAPI + Docker + Hugging Face Spaces
