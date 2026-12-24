# Bank-Marketing-Prediction

## Project Overview

This project focuses on predicting whether a customer will subscribe to a term deposit based on their demographic, financial, and campaign-related information.

The system uses supervised machine learning algorithms to analyze customer data and identify potential subscribers, helping banking institutions make more informed marketing decisions and improve campaign efficiency.

A Streamlit-based web application is also developed to allow users to enter customer details and obtain subscription predictions.

## Objectives

- Analyze customer data to identify patterns influencing term deposit subscriptions.
- Perform data preprocessing and exploratory data analysis.
- Implement and compare multiple machine learning classification algorithms.
- Identify the best-performing model using evaluation metrics.
- Develop an interactive web application for real-time predictions.

## Dataset

**Source:** [UCI Machine Learning Repository – Bank Marketing Dataset](https://archive.ics.uci.edu/dataset/222/bank+marketing)

- Total Records: 45,211
- Features: 16
- Target Variable: Term Deposit Subscription (`yes` / `no`)

The dataset contains customer demographic information, financial details, and previous marketing campaign information.

## Technologies Used

- **Programming Language:** Python
- **Data Analysis:** Pandas, NumPy
- **Data Visualization:** Matplotlib, Seaborn
- **Machine Learning:** Scikit-learn
- **Class Imbalance Handling:** Imbalanced-learn (SMOTE)
- **Model Serialization:** Pickle, Joblib
- **Web Framework:** Streamlit
- **Development Environment:** Jupyter Notebook

## Machine Learning Algorithms

Five supervised classification algorithms were implemented and evaluated:

1. Logistic Regression
2. Decision Tree
3. Random Forest
4. Support Vector Machine (SVM)
5. K-Nearest Neighbors (KNN)

## Model Performance

The models were compared using Accuracy, Precision, Recall, and F1-Score.

| Algorithm | Accuracy |
|---|---:|
| Logistic Regression | 82% |
| Decision Tree | 84% |
| Random Forest | 88% |
| Support Vector Machine | 83% |
| K-Nearest Neighbors | 83% |

**Best Performing Model:** Random Forest Classifier

The Random Forest model achieved the highest accuracy of 88% and was selected for the Streamlit application.

## Streamlit Web Application

An interactive web application was developed using Streamlit.

Users can provide customer information, including:

- Age, job, marital status, and education
- Account balance
- Housing and personal loan status
- Campaign contact information
- Previous campaign outcomes

The application processes the input using the saved preprocessing components and generates a prediction indicating whether the customer is likely to subscribe to a term deposit.

## Project Structure

```text
Bank-Marketing-Prediction/
│
├── app.py
├── ca.ipynb
├── bankCA.csv
├── scaler.pkl
├── columns.pkl
├── encoder.pkl
├── requirements.txt
├── README.md
├── Research Paper 12309825.pdf
└── .gitignore
```

**Note:** The trained `model.pkl` file is excluded from this GitHub repository because of its large file size. It is retained locally for running the Streamlit application.

## Installation and Execution

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to the Project Directory

```bash
cd Bank-Marketing-Prediction
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Streamlit Application

```bash
streamlit run app.py
```

**Important:** Running the prediction application requires the trained `model.pkl` file, which is not included in this repository.

## Research Paper

The research paper documents the methodology, preprocessing techniques, algorithm implementation, comparative evaluation, results, conclusion, and future scope of this project.

Refer to `Research Paper 12309825.pdf` for detailed research documentation.

## Future Scope

- Improve prediction performance through advanced ensemble learning techniques.
- Apply SHAP for model interpretability and feature importance analysis.
- Deploy the Streamlit application on a cloud platform.
- Incorporate additional customer attributes and marketing campaign data.
- Explore advanced techniques for handling imbalanced datasets.

## Author

**Aadarsh Kumar**

Computer Science and Engineering | Data Science

Lovely Professional University

---

*This project was developed as part of an academic research and machine learning implementation initiative.*
