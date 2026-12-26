# 🩺 Kidney Health Risk Prediction System
## 📌 Project Overview

Chronic Kidney Disease (CKD) is a medical condition that requires careful evaluation of multiple clinical indicators.

This project uses supervised Machine Learning classification algorithms to analyze structured patient data and predict whether a record belongs to the CKD or Not CKD class.

The trained model is integrated into a web application using FastAPI and Streamlit, with Docker for containerization.


## ⚙️ Machine Learning Workflow

The project follows these steps:

1. Project Introduction
2. Reading Data
3. Data Understanding
4. Data Cleaning and Preparation
5. Exploratory Data Analysis (EDA)
6. Data Visualization
7. Feature Engineering
8. Categorical Encoding
9. Train-Test Split
10. Feature Scaling
11. Model Building
12. Model Evaluation
13. Model Comparison
14. Best Model Selection
15. Model Saving

**Data preprocessing is implemented using Scikit-learn Pipelines and ColumnTransformer to prevent data leakage between training and testing data.**

## 🤖 Machine Learning Models

The following classification algorithms are evaluated:

- Logistic Regression
- K-Nearest Neighbors (KNN)
- Support Vector Machine (SVM)
- Decision Tree Classifier
- Random Forest Classifier
- Gradient Boosting Classifier

The best-performing pipeline is selected based on cross-validation results and evaluated on a separate test set.



## 🛠️ Technologies & Tools

**Programming & Data Analysis**
- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn

**Machine Learning**
- Scikit-learn
- Joblib

**MLOps & Deployment**
- GitHub
- FastAPI
- Streamlit
- Docker
- Docker Compose



Access the services:

| Service | URL |
|---|---|
| Streamlit | http://localhost:8501 |
| FastAPI | http://localhost:8000 |
| API Documentation | http://localhost:8000/docs |

Stop the containers:

```bash
docker compose down
```


## 👨‍💻 Author

**Amr Mahmoud**

Mechatronics Engineer | AI & Machine Learning Enthusiast



⭐ If you find this project useful, feel free to explore the repository and share your feedback.

**Educational Disclaimer:** Model predictions represent outputs learned from a limited historical dataset. They do not establish the presence or absence of kidney disease in an individual.