# Loan Approval Prediction Using Machine Learning

An end-to-end Machine Learning project that predicts whether a loan application is **Approved** or **Rejected** using applicant financial and demographic information. The trained model is deployed as a REST API using **FastAPI, Docker, and Render**.

## Project Links

| Resource | Link |
|---|---|
| GitHub Repository | [View Source Code](https://github.com/veera6102/loan-approval-prediction-pipline) |
| Live API | [Open API](https://loan-approval-prediction-pipline.onrender.com/) |
| API Health Check | [Check Health](https://loan-approval-prediction-pipline.onrender.com/health) |
| Swagger API Documentation | [Open API Docs](https://loan-approval-prediction-pipline.onrender.com/docs) |

## 1. Project Overview

The Loan Approval Prediction project is an end-to-end machine learning application developed to predict loan approval status based on applicant details.

Multiple machine learning classification algorithms are trained and evaluated. The Gradient Boosting Classifier is selected as the best-performing model and integrated with FastAPI to provide predictions through a REST API.

The application is containerized using Docker and deployed on Render.

## 2. Project Objectives

- Understand and analyze loan application data.
- Perform data preprocessing and cleaning.
- Apply feature engineering techniques.
- Train multiple machine learning classification algorithms.
- Evaluate and compare model performance.
- Select and validate the best-performing model.
- Develop a loan prediction system.
- Build a REST API using FastAPI.
- Deploy the API using Docker and Render.

## 3. Technologies and Tools

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data manipulation |
| NumPy | Numerical operations |
| Scikit-learn | Machine learning |
| SciPy | Scientific computing |
| Joblib | Model serialization |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| FastAPI | REST API development |
| Uvicorn | API server |
| Pydantic | Input validation |
| Docker | Application containerization |
| Render | Cloud deployment |
| Jupyter Notebook | Data understanding and EDA |
| VS Code | Development environment |

## 4. Dataset Information

The project uses a loan approval dataset containing:

- Total records: 4,269
- Total columns: 13
- Identifier column: `loan_id`
- Input features: 11
- Target column: `loan_status`

### Numerical Features

1. `no_of_dependents`
2. `income_annum`
3. `loan_amount`
4. `loan_term`
5. `cibil_score`
6. `residential_assets_value`
7. `commercial_assets_value`
8. `luxury_assets_value`
9. `bank_asset_value`

### Categorical Features

1. `education`
2. `self_employed`

### Target Variable

| Loan Status | Encoded Value |
|---|---:|
| Approved | 1 |
| Rejected | 0 |

The dataset is not included in the Docker deployment or Git repository. Provide the dataset locally when running the complete training pipeline.

## 5. Project Workflow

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
12. Render Deployment

## 6. Data Preprocessing

The following preprocessing operations are performed:

- Removed the unnecessary `loan_id` column.
- Cleaned categorical and target values.
- Converted target labels into numerical values.
- Separated input features and target variable.
- Split the dataset into training and testing sets.
- Used stratified sampling to maintain class proportions.

### Dataset Splitting

| Dataset | Percentage | Records |
|---|---:|---:|
| Training | 80% | 3,415 |
| Testing | 20% | 854 |
| Total | 100% | 4,269 |

## 7. Feature Engineering

Scikit-learn's `ColumnTransformer` is used for feature transformation.

**Numerical Transformation**
- StandardScaler is used to standardize numerical features.

**Categorical Transformation**
- OneHotEncoder converts categorical values into numerical representations.
- `handle_unknown="ignore"` handles previously unseen categories.

The fitted preprocessing object is saved as:

`saved_models/preprocessor.pkl`

## 8. Machine Learning Algorithms

Six classification algorithms were trained and evaluated:

1. Logistic Regression
2. Decision Tree Classifier
3. Random Forest Classifier
4. Support Vector Machine (SVM)
5. K-Nearest Neighbors (KNN)
6. Gradient Boosting Classifier

## 9. Model Evaluation

The models were evaluated using:

- Accuracy
- Precision
- Recall
- F1-score

### Model Comparison

| Model | Test Accuracy |
|---|---:|
| Gradient Boosting | 98.24% |
| Random Forest | 98.13% |
| Decision Tree | 97.89% |
| SVM | 94.61% |
| Logistic Regression | 91.45% |
| KNN | 89.58% |

### Selected Model

**Gradient Boosting Classifier**

- Test Accuracy: 98.24%
- Test F1-score: 0.9859
- 5-Fold Cross-Validation Mean F1-score: 0.9819

The selected model is saved as:

`saved_models/best_model.pkl`

*Note: These results are based on the available dataset and do not guarantee real-world loan approval accuracy.*

## 10. FastAPI Development

FastAPI is used to expose the trained machine learning model through REST API endpoints.

The API loads the saved model and preprocessing object to generate predictions for new loan applications.

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API home and status |
| GET | `/health` | API health check |
| POST | `/predict` | Predict loan approval status |
| GET | `/docs` | Interactive Swagger documentation |

### Prediction Input Features

The `/predict` endpoint accepts 11 input features:

- `no_of_dependents`
- `education`
- `self_employed`
- `income_annum`
- `loan_amount`
- `loan_term`
- `cibil_score`
- `residential_assets_value`
- `commercial_assets_value`
- `luxury_assets_value`
- `bank_asset_value`

Pydantic validates the incoming application data.

### Example JSON Request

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

### Example JSON Response

```json
{
  "prediction": "Approved",
  "prediction_value": 1,
  "status": "success"
}
```

The actual prediction depends on the submitted input values.

## 11. Docker Configuration

Docker is used to package the API application and its dependencies into a container.

The Dockerfile configures:

- Python base image
- Working directory
- Dependency installation
- Project file copying
- Application startup command
- Render-compatible port configuration

The API listens on the port provided by the Render `PORT` environment variable.

## 12. Render Deployment

The FastAPI application is deployed on **Render** using Docker.

### Deployment Details

| Item | Configuration |
|---|---|
| Platform | Render |
| Service Type | Web Service |
| Runtime | Docker |
| Framework | FastAPI |
| ASGI Server | Uvicorn |
| Containerization | Docker |
| Public URL | https://loan-approval-prediction-pipline.onrender.com |

### Live Application

- [Open Live API](https://loan-approval-prediction-pipline.onrender.com/)
- [API Health Check](https://loan-approval-prediction-pipline.onrender.com/health)
- [Swagger Documentation](https://loan-approval-prediction-pipline.onrender.com/docs)

The application provides prediction functionality through API endpoints without requiring a separate frontend.

## 13. Project Directory Structure

```text
LOAN_APPROVAL_PRDICTION/
│
├── api/
│   ├── __init__.py
│   └── app.py
│
├── app/
│   ├── __init__.py
│   └── app.py
│
├── notebooks/
│
├── saved_models/
│   ├── best_model.pkl
│   ├── preprocessor.pkl
│   └── .gitkeep
│
├── src/
│   ├── data/
│   │   └── data_loader.py
│   ├── preprocessing/
│   │   └── preprocess.py
│   ├── features/
│   │   └── feature_engineering.py
│   ├── models/
│   │   ├── train.py
│   │   ├── select_best_model.py
│   │   └── predict.py
│   └── evaluation/
│       ├── evaluate.py
│       └── validation.py
│
├── config.py
├── main.py
├── test_prediction.py
├── requirements.txt
├── Dockerfile
├── .dockerignore
├── .gitignore
└── README.md
```

The dataset and generated reports are excluded from the repository and Docker build context.

## 14. Installation and Setup

### Step 1: Clone the Repository

```bash
git clone https://github.com/veera6102/loan-approval-prediction-pipline.git
```

### Step 2: Navigate to the Project

```bash
cd LOAN_APPROVAL_PRDICTION
```

Use the actual directory name created by Git when cloning.

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Environment

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Machine Learning Pipeline

After placing the dataset at the path configured in `config.py`, run:

```bash
python main.py
```

### Step 7: Start the FastAPI Server

```bash
python -m uvicorn api.app:app --reload
```

### Step 8: Open Local API Documentation

```text
http://127.0.0.1:8000/docs
```

Use Swagger UI to test the prediction endpoint.

## 15. Testing

The project includes testing and validation of:

- Model prediction
- API startup
- API health check
- Swagger documentation
- Valid prediction requests
- Invalid input validation

## 16. Limitations

- The model is trained using a dataset of 4,269 records.
- Model performance may vary on different datasets.
- Predictions depend on the quality of the input data.
- The application is intended for educational and demonstration purposes.
- Predictions should not be treated as actual financial approval decisions.

## 17. Future Enhancements

- Experiment with additional machine learning algorithms.
- Perform hyperparameter optimization.
- Improve model interpretability.
- Add API monitoring.
- Implement automated model retraining.
- Explore additional real-world loan datasets.

## 18. Conclusion

The Loan Approval Prediction project demonstrates an end-to-end machine learning workflow, from dataset understanding and preprocessing to model training, evaluation, validation, and deployment.

The Gradient Boosting Classifier achieved the best performance among the evaluated models. FastAPI provides REST API access to the trained model, while Docker and Render provide the deployment environment.

This project demonstrates the practical integration of machine learning, Python development, API engineering, and cloud deployment.

## 19. Author

**Project:** Loan Approval Prediction Using Machine Learning  
**Domain:** Machine Learning / Data Science  
**Programming Language:** Python  
**Framework:** FastAPI  
**Deployment:** Docker + Render

### Project Repository

[GitHub Repository](https://github.com/veera6102/loan-approval-prediction-pipline)

### Live Deployment

[Loan Approval Prediction API](https://loan-approval-prediction-pipline.onrender.com/)
