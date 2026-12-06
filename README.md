<!-- ═══════════════ HEADER BANNER (gradient) ═══════════════ -->
<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=12,20,24&height=230&section=header&text=Loan%20Approval%20Prediction&fontSize=46&fontColor=ffffff&animation=fadeIn&fontAlignY=36&desc=End-to-End%20Machine%20Learning%20%E2%80%A2%20FastAPI%20%E2%80%A2%20Docker%20%E2%80%A2%20Render&descSize=18&descAlignY=58" width="100%" alt="Loan Approval Prediction banner"/>

<a href="https://github.com/veera6102/loan-approval-prediction-pipline">
  <img src="https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=22&pause=1000&color=7C3AED&center=true&vCenter=true&width=700&lines=%F0%9F%8F%A6+Predict+Loan+Approved+or+Rejected;%F0%9F%A4%96+Gradient+Boosting+%E2%80%94+98.24%25+Accuracy;%E2%9A%A1+Served+as+a+REST+API+with+FastAPI;%F0%9F%90%B3+Containerized+with+Docker;%E2%98%81%EF%B8%8F+Live+on+Render" alt="Typing animation"/>
</a>

<br/>

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=for-the-badge&logo=docker&logoColor=white)
![Render](https://img.shields.io/badge/Render-46E3B7?style=for-the-badge&logo=render&logoColor=black)

![Accuracy](https://img.shields.io/badge/Accuracy-98.24%25-brightgreen?style=flat-square)
![F1](https://img.shields.io/badge/F1--Score-0.9859-blueviolet?style=flat-square)
![CV](https://img.shields.io/badge/5--Fold%20CV%20F1-0.9819-orange?style=flat-square)
![Records](https://img.shields.io/badge/Records-4%2C269-blue?style=flat-square)
![Models](https://img.shields.io/badge/Models%20Compared-6-ff69b4?style=flat-square)

<br/>

### 🚀 Quick Links

<a href="https://github.com/veera6102/loan-approval-prediction-pipline"><img src="https://img.shields.io/badge/%F0%9F%92%BB_Source_Code-181717?style=for-the-badge&logo=github"/></a>
<a href="https://loan-approval-prediction-pipline.onrender.com/"><img src="https://img.shields.io/badge/%F0%9F%8C%90_Live_API-7C3AED?style=for-the-badge"/></a>
<a href="https://loan-approval-prediction-pipline.onrender.com/health"><img src="https://img.shields.io/badge/%F0%9F%92%9A_Health_Check-16A34A?style=for-the-badge"/></a>
<a href="https://loan-approval-prediction-pipline.onrender.com/docs"><img src="https://img.shields.io/badge/%F0%9F%93%98_Swagger_Docs-0EA5E9?style=for-the-badge"/></a>

</div>

<br/>

> 💡 **TL;DR** — Send an applicant's financial and demographic details to the API and get back **Approved ✅** or **Rejected ❌**.

---

## 📑 Table of Contents

| | | |
|---|---|---|
| [📖 Overview](#-project-overview) | [🎯 Objectives](#-project-objectives) | [🧰 Tech Stack](#-technologies-and-tools) |
| [🗂️ Dataset](#dataset-information) | [🔄 Workflow](#-project-workflow) | [🧹 Preprocessing](#-data-preprocessing) |
| [⚙️ Features](#feature-engineering) | [🤖 Algorithms](#-machine-learning-algorithms) | [📊 Evaluation](#-model-evaluation) |
| [⚡ FastAPI](#-fastapi-development) | [🐳 Docker](#-docker-configuration) | [☁️ Deployment](#render-deployment) |
| [📁 Structure](#-project-directory-structure) | [🛠️ Setup](#installation-and-setup) | [🧪 Testing](#-testing) |
| [⚠️ Limitations](#limitations) | [🔮 Future](#-future-enhancements) | [🏁 Conclusion](#-conclusion) |

---

## 📖 Project Overview

The **Loan Approval Prediction** project is an end-to-end machine learning application that predicts loan approval status from applicant details.

Multiple classification algorithms are trained and evaluated. The **Gradient Boosting Classifier** is selected as the best-performing model and integrated with **FastAPI** to provide predictions through a REST API.

The application is containerized with **Docker** and deployed on **Render**.

```mermaid
flowchart LR
    A[👤 Applicant Data] --> B[🧹 Preprocessing]
    B --> C[⚙️ Feature Engineering]
    C --> D[🤖 Gradient Boosting Model]
    D --> E{📊 Prediction}
    E -->|1| F[✅ Approved]
    E -->|0| G[❌ Rejected]

    style A fill:#7C3AED,stroke:#5B21B6,color:#fff
    style B fill:#2563EB,stroke:#1E40AF,color:#fff
    style C fill:#0891B2,stroke:#155E75,color:#fff
    style D fill:#EA580C,stroke:#9A3412,color:#fff
    style F fill:#16A34A,stroke:#166534,color:#fff
    style G fill:#DC2626,stroke:#991B1B,color:#fff
```

---

## 🎯 Project Objectives

- 🔍 Understand and analyze loan application data
- 🧹 Perform data preprocessing and cleaning
- 🛠️ Apply feature engineering techniques
- 🤖 Train multiple machine learning classification algorithms
- 📏 Evaluate and compare model performance
- 🏆 Select and validate the best-performing model
- 💳 Develop a loan prediction system
- ⚡ Build a REST API using FastAPI
- 🚢 Deploy the API using Docker and Render

---

## 🧰 Technologies and Tools

<div align="center">

<img src="https://skillicons.dev/icons?i=python,fastapi,docker,pandas,numpy,sklearn,jupyter,vscode&perline=8" alt="Tech icons"/>

</div>

| | Technology | Purpose |
|:-:|---|---|
| 🐍 | **Python** | Programming language |
| 🐼 | **Pandas** | Data manipulation |
| 🔢 | **NumPy** | Numerical operations |
| 🧠 | **Scikit-learn** | Machine learning |
| 🔬 | **SciPy** | Scientific computing |
| 💾 | **Joblib** | Model serialization |
| 📈 | **Matplotlib** | Data visualization |
| 🎨 | **Seaborn** | Statistical visualization |
| ⚡ | **FastAPI** | REST API development |
| 🦄 | **Uvicorn** | API server |
| 🛡️ | **Pydantic** | Input validation |
| 🐳 | **Docker** | Application containerization |
| ☁️ | **Render** | Cloud deployment |
| 📓 | **Jupyter Notebook** | Data understanding and EDA |
| 💻 | **VS Code** | Development environment |

---

<a id="dataset-information"></a>

## 🗂️ Dataset Information

<div align="center">

| 📦 Total Records | 🧱 Total Columns | 🔑 Identifier | 🎛️ Input Features | 🎯 Target |
|:-:|:-:|:-:|:-:|:-:|
| **4,269** | **13** | `loan_id` | **11** | `loan_status` |

</div>

<table>
<tr>
<td width="50%" valign="top">

### 🔢 Numerical Features

1. `no_of_dependents`
2. `income_annum`
3. `loan_amount`
4. `loan_term`
5. `cibil_score`
6. `residential_assets_value`
7. `commercial_assets_value`
8. `luxury_assets_value`
9. `bank_asset_value`

</td>
<td width="50%" valign="top">

### 🏷️ Categorical Features

1. `education`
2. `self_employed`

### 🎯 Target Variable

| Loan Status | Encoded Value |
|---|:-:|
| ✅ Approved | `1` |
| ❌ Rejected | `0` |

</td>
</tr>
</table>

> 📌 **Note:** The dataset is not included in the Docker deployment or Git repository. Provide the dataset locally when running the complete training pipeline.

---

## 🔄 Project Workflow

```mermaid
flowchart TD
    S1[1️⃣ Dataset Understanding] --> S2["2️⃣ Exploratory Data Analysis (EDA)"]
    S2 --> S3[3️⃣ Data Preprocessing]
    S3 --> S4[4️⃣ Feature Engineering]
    S4 --> S5[5️⃣ Model Training]
    S5 --> S6[6️⃣ Model Evaluation]
    S6 --> S7[7️⃣ Best Model Selection]
    S7 --> S8[8️⃣ Model Validation]
    S8 --> S9[9️⃣ Prediction System Development]
    S9 --> S10[🔟 FastAPI Development]
    S10 --> S11[🐳 Docker Configuration]
    S11 --> S12[☁️ Render Deployment]

    style S1 fill:#7C3AED,color:#fff
    style S2 fill:#6D28D9,color:#fff
    style S3 fill:#2563EB,color:#fff
    style S4 fill:#0284C7,color:#fff
    style S5 fill:#0891B2,color:#fff
    style S6 fill:#0D9488,color:#fff
    style S7 fill:#16A34A,color:#fff
    style S8 fill:#65A30D,color:#fff
    style S9 fill:#CA8A04,color:#fff
    style S10 fill:#EA580C,color:#fff
    style S11 fill:#DC2626,color:#fff
    style S12 fill:#BE185D,color:#fff
```

---

## 🧹 Data Preprocessing

- 🗑️ Removed the unnecessary `loan_id` column
- ✨ Cleaned categorical and target values
- 🔄 Converted target labels into numerical values
- ✂️ Separated input features and target variable
- 🔀 Split the dataset into training and testing sets
- ⚖️ Used **stratified sampling** to maintain class proportions

### 🔀 Dataset Splitting

| Dataset | Share | Visual | Records |
|---|:-:|---|--:|
| 🏋️ Training | 80% | 🟩🟩🟩🟩🟩🟩🟩🟩⬜⬜ | 3,415 |
| 🧪 Testing | 20% | 🟦🟦⬜⬜⬜⬜⬜⬜⬜⬜ | 854 |
| 📦 **Total** | **100%** | | **4,269** |

---

<a id="feature-engineering"></a>

## ⚙️ Feature Engineering

Scikit-learn's **`ColumnTransformer`** is used for feature transformation.

| 🔢 Numerical | 🏷️ Categorical |
|---|---|
| **StandardScaler** standardizes numerical features | **OneHotEncoder** converts categories into numbers |
| | `handle_unknown="ignore"` handles unseen categories |

💾 The fitted preprocessing object is saved as:

```text
saved_models/preprocessor.pkl
```

---

## 🤖 Machine Learning Algorithms

Six classification algorithms were trained and evaluated:

| # | Algorithm |
|:-:|---|
| 1️⃣ | 📉 Logistic Regression |
| 2️⃣ | 🌳 Decision Tree Classifier |
| 3️⃣ | 🌲 Random Forest Classifier |
| 4️⃣ | 🧭 Support Vector Machine (SVM) |
| 5️⃣ | 📍 K-Nearest Neighbors (KNN) |
| 6️⃣ | 🚀 Gradient Boosting Classifier |

---

## 📊 Model Evaluation

Models were evaluated using **Accuracy**, **Precision**, **Recall** and **F1-score**.

### 🏁 Model Comparison

| Rank | Model | Test Accuracy | Performance |
|:-:|---|--:|---|
| 🥇 | **Gradient Boosting** | **98.24%** | `████████████████████████░` |
| 🥈 | Random Forest | 98.13% | `████████████████████████░` |
| 🥉 | Decision Tree | 97.89% | `████████████████████████░` |
| 4️⃣ | SVM | 94.61% | `███████████████████████░░` |
| 5️⃣ | Logistic Regression | 91.45% | `██████████████████████░░░` |
| 6️⃣ | KNN | 89.58% | `██████████████████████░░░` |

### 🏆 Selected Model — Gradient Boosting Classifier

<div align="center">

| 🎯 Test Accuracy | 📐 Test F1-score | 🔁 5-Fold CV Mean F1 |
|:-:|:-:|:-:|
| **98.24%** | **0.9859** | **0.9819** |

</div>

💾 Saved as:

```text
saved_models/best_model.pkl
```

> ⚠️ *These results are based on the available dataset and do not guarantee real-world loan approval accuracy.*

---

## ⚡ FastAPI Development

FastAPI exposes the trained model through REST endpoints. The API loads the saved model and preprocessing object to generate predictions for new loan applications.

### 🔌 API Endpoints

| Method | Endpoint | Description |
|:-:|---|---|
| ![GET](https://img.shields.io/badge/GET-16A34A?style=flat-square) | `/` | 🏠 API home and status |
| ![GET](https://img.shields.io/badge/GET-16A34A?style=flat-square) | `/health` | 💚 API health check |
| ![POST](https://img.shields.io/badge/POST-EA580C?style=flat-square) | `/predict` | 🔮 Predict loan approval status |
| ![GET](https://img.shields.io/badge/GET-16A34A?style=flat-square) | `/docs` | 📘 Interactive Swagger documentation |

### 📥 Prediction Input Features

The `/predict` endpoint accepts **11 input features**, validated by **Pydantic** 🛡️:

`no_of_dependents` · `education` · `self_employed` · `income_annum` · `loan_amount` · `loan_term` · `cibil_score` · `residential_assets_value` · `commercial_assets_value` · `luxury_assets_value` · `bank_asset_value`

<table>
<tr>
<td width="50%" valign="top">

#### 📤 Example JSON Request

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

</td>
<td width="50%" valign="top">

#### 📥 Example JSON Response

```json
{
  "prediction": "Approved",
  "prediction_value": 1,
  "status": "success"
}
```

> The actual prediction depends on the submitted input values.

</td>
</tr>
</table>

```mermaid
sequenceDiagram
    participant U as 👤 Client
    participant A as ⚡ FastAPI
    participant P as 🧹 Preprocessor
    participant M as 🤖 Model
    U->>A: POST /predict (JSON)
    A->>A: 🛡️ Pydantic validation
    A->>P: Transform features
    P->>M: Scaled + encoded data
    M-->>A: 0 or 1
    A-->>U: Approved ✅ / Rejected ❌
```

---

## 🐳 Docker Configuration

Docker packages the API application and its dependencies into a container. The Dockerfile configures:

- 🐍 Python base image
- 📂 Working directory
- 📦 Dependency installation
- 📋 Project file copying
- ▶️ Application startup command
- 🔌 Render-compatible port configuration

The API listens on the port provided by the Render **`PORT`** environment variable.

---

<a id="render-deployment"></a>

## ☁️ Render Deployment

The FastAPI application is deployed on **Render** using Docker.

| Item | Configuration |
|---|---|
| ☁️ Platform | Render |
| 🧩 Service Type | Web Service |
| 🐳 Runtime | Docker |
| ⚡ Framework | FastAPI |
| 🦄 ASGI Server | Uvicorn |
| 📦 Containerization | Docker |
| 🌐 Public URL | https://loan-approval-prediction-pipline.onrender.com |

<div align="center">

<a href="https://loan-approval-prediction-pipline.onrender.com/"><img src="https://img.shields.io/badge/%F0%9F%8C%90_Open_Live_API-7C3AED?style=for-the-badge"/></a>
<a href="https://loan-approval-prediction-pipline.onrender.com/health"><img src="https://img.shields.io/badge/%F0%9F%92%9A_API_Health_Check-16A34A?style=for-the-badge"/></a>
<a href="https://loan-approval-prediction-pipline.onrender.com/docs"><img src="https://img.shields.io/badge/%F0%9F%93%98_Swagger_Documentation-0EA5E9?style=for-the-badge"/></a>

</div>

The application provides prediction functionality through API endpoints without requiring a separate frontend.

---

## 📁 Project Directory Structure

<details>
<summary><b>📂 Click to expand the project tree</b></summary>

```text
LOAN_APPROVAL_PRDICTION/
│
├── 🌐 api/
│   ├── __init__.py
│   └── app.py
│
├── 📱 app/
│   ├── __init__.py
│   └── app.py
│
├── 📓 notebooks/
│
├── 💾 saved_models/
│   ├── best_model.pkl
│   ├── preprocessor.pkl
│   └── .gitkeep
│
├── 🧠 src/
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
├── ⚙️ config.py
├── ▶️ main.py
├── 🧪 test_prediction.py
├── 📦 requirements.txt
├── 🐳 Dockerfile
├── 🚫 .dockerignore
├── 🚫 .gitignore
└── 📖 README.md
```

</details>

> 🔒 The dataset and generated reports are excluded from the repository and Docker build context.

---

<a id="installation-and-setup"></a>

## 🛠️ Installation and Setup

<details open>
<summary><b>🚀 Run it locally in 8 steps</b></summary>

<br/>

**1️⃣ Clone the repository**

```bash
git clone https://github.com/veera6102/loan-approval-prediction-pipline.git
```

**2️⃣ Navigate to the project**

```bash
cd loan-approval-prediction-pipline
```

> Use the actual directory name created by Git when cloning.

**3️⃣ Create a virtual environment**

```bash
python -m venv venv
```

**4️⃣ Activate the environment**

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

**5️⃣ Install dependencies**

```bash
pip install -r requirements.txt
```

**6️⃣ Run the machine learning pipeline**

After placing the dataset at the path configured in `config.py`:

```bash
python main.py
```

**7️⃣ Start the FastAPI server**

```bash
python -m uvicorn api.app:app --reload
```

**8️⃣ Open the local API documentation**

```text
http://127.0.0.1:8000/docs
```

Use Swagger UI to test the prediction endpoint. 🎉

</details>

---

## 🧪 Testing

The project includes testing and validation of:

- ✅ Model prediction
- ✅ API startup
- ✅ API health check
- ✅ Swagger documentation
- ✅ Valid prediction requests
- ✅ Invalid input validation

---

<a id="limitations"></a>

## ⚠️ Limitations

- 📉 The model is trained on a dataset of 4,269 records
- 🔀 Performance may vary on different datasets
- 🧾 Predictions depend on the quality of the input data
- 🎓 The application is intended for educational and demonstration purposes
- 🚫 Predictions should **not** be treated as actual financial approval decisions

---

## 🔮 Future Enhancements

- [ ] 🧪 Experiment with additional machine learning algorithms
- [ ] 🎛️ Perform hyperparameter optimization
- [ ] 🔎 Improve model interpretability
- [ ] 📡 Add API monitoring
- [ ] 🔁 Implement automated model retraining
- [ ] 🌍 Explore additional real-world loan datasets

---

## 🏁 Conclusion

The Loan Approval Prediction project demonstrates an end-to-end machine learning workflow, from dataset understanding and preprocessing to model training, evaluation, validation and deployment.

The **Gradient Boosting Classifier** achieved the best performance among the evaluated models. FastAPI provides REST API access to the trained model, while Docker and Render provide the deployment environment.

This project demonstrates the practical integration of **machine learning**, **Python development**, **API engineering** and **cloud deployment**. 🚀

---

## 👨‍💻 Author

<div align="center">

| | |
|---|---|
| 📌 **Project** | Loan Approval Prediction Using Machine Learning |
| 🧬 **Domain** | Machine Learning / Data Science |
| 🐍 **Language** | Python |
| ⚡ **Framework** | FastAPI |
| 🚢 **Deployment** | Docker + Render |

<br/>

<a href="https://github.com/veera6102/loan-approval-prediction-pipline"><img src="https://img.shields.io/badge/%E2%AD%90_GitHub_Repository-181717?style=for-the-badge&logo=github"/></a>
<a href="https://loan-approval-prediction-pipline.onrender.com/"><img src="https://img.shields.io/badge/%F0%9F%8C%90_Live_Deployment-7C3AED?style=for-the-badge"/></a>

<br/><br/>

**If you like this project, give it a ⭐ — it really helps!**

</div>

<img src="https://capsule-render.vercel.app/api?type=waving&color=gradient&customColorList=12,20,24&height=120&section=footer" width="100%" alt="Footer wave"/>
