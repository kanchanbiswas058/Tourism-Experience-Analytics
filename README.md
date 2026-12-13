# Tourism Experience Analytics: Classification, Prediction & Recommendation System

## Project Overview

Tourism Experience Analytics is an end-to-end data analytics and machine learning project designed to analyze tourism visitor behavior, predict attraction ratings, classify visitor preferences, and recommend tourist attractions based on historical ratings.

The project uses Python, SQL, Machine Learning, and Streamlit to transform raw tourism data into meaningful insights and interactive predictions.

## Objectives

- Analyze tourism transactions and visitor behavior.
- Identify popular tourist attractions and categories.
- Understand visitor ratings and seasonal patterns.
- Predict attraction ratings using Regression.
- Classify visitor visit modes using Machine Learning.
- Recommend attractions based on category and historical ratings.
- Build an interactive Streamlit application.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and machine learning |
| Pandas & NumPy | Data cleaning and manipulation |
| Matplotlib & Seaborn | Exploratory data visualization |
| SQL (SQLite) | Data querying and analysis |
| Scikit-learn | Machine learning models |
| Streamlit | Interactive web application |
| Google Colab | Development environment |

## Dataset Description

The project uses tourism-related datasets containing information about:

- Transactions
- Users
- Tourist attractions
- Cities
- Countries
- Regions
- Continents
- Visit modes
- Attraction categories

**Transaction records:** 52,930

**Unique users:** 33,530

**Attractions with transaction history:** 30

## Project Workflow

### 1. Data Cleaning and Preparation
- Handled missing values and inconsistent entries.
- Checked and removed duplicate records where necessary.
- Standardized attraction categories.
- Validated relationships between datasets.
- Prepared clean datasets for analysis.

### 2. Exploratory Data Analysis (EDA)

Performed analysis to understand:

- Year-wise and month-wise tourism trends.
- Visitor ratings distribution.
- Visit mode distribution.
- Most popular tourist attractions.
- Attraction category performance.
- Visitor distribution by continent.
- Average ratings across visit modes.

### 3. SQL Analysis

Used SQLite to perform:
- SELECT and WHERE queries.
- GROUP BY and ORDER BY.
- Aggregate functions such as COUNT and AVG.
- JOIN operations.
- Tourism transaction and attraction analysis.

### 4. Machine Learning

**A. Regression – Attraction Rating Prediction**

- Algorithm: Random Forest Regressor
- Target: Attraction Rating
- Evaluation metrics:
  - MAE: 0.736
  - RMSE: 0.945
  - R² Score: 0.051

**B. Classification – Visit Mode Prediction**

- Algorithm: Random Forest Classifier
- Target: Visit Mode
- Evaluation metrics:
  - Accuracy: 31.3%
  - Macro F1-score: 0.26
  - Weighted F1-score: 0.34

The classification dataset had an imbalanced target distribution. The model showed better macro F1-score than the majority-class baseline, although overall predictive performance remains limited.

### 5. Recommendation System

Developed a category-based attraction recommendation system using:

- Average attraction ratings.
- Total visitor counts.
- Attraction categories.

The system ranks attractions based on historical ratings and visitor counts.

### 6. Streamlit Application

Developed an interactive application with four sections:

1. **Overview:** Key project statistics and dataset overview.
2. **Tourism Analytics:** Interactive charts and tourism insights.
3. **ML Predictions:** Attraction rating and visit mode predictions.
4. **Recommendations:** Category-based tourist attraction recommendations.

## Key Insights

- The average visitor rating was 4.16 out of 5.
- Approximately 79.16% of visitors gave ratings of 4 or 5.
- Couples represented the largest visit-mode group.
- August recorded the highest number of visits.
- Sacred Monkey Forest Sanctuary was the most visited attraction in the transaction dataset.
- Water Parks recorded an average rating of 4.65.

## Limitations

- The regression model has limited explanatory power.
- Visit mode classification is affected by class imbalance.
- Only 30 attractions had transaction history, limiting recommendation coverage.
- The recommendation system is category-based, not personalized.
- Sparse records in recent years limit reliable trend interpretation.

## Project Outcome

Successfully developed an end-to-end tourism analytics solution combining data cleaning, exploratory analysis, SQL, machine learning, recommendation logic, and an interactive Streamlit application.

The project demonstrates practical skills in data analytics, Python programming, SQL, machine learning, and data visualization.

## Author
Kanchan Biswas

GitHub: https://github.com/kanchanbiswas058

LinkedIn: https://www.linkedin.com/in/kanchan-biswas-44988122a/

**Tools:** Python | SQL | Machine Learning | Streamlit
