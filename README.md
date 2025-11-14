# 🎮 Steam Game Data Analysis — Educational Project

This repository contains a Jupyter Notebook focused on exploring and analyzing data from the Steam platform.  
The project is **purely educational**, with the main goal of practicing data analysis workflows, improving familiarity with Python data science tools, and understanding the strengths and limitations of linear regression.

---

## 📚 Project Overview

This project serves as a **learning milestone** in my journey into data analytics.  
The notebook demonstrates a complete, well-structured workflow, including:

- Fetching game data from an API using `requests`
- Saving and loading datasets with `CSV`
- Cleaning and preparing data using **pandas**
- Working with numerical transformations using **NumPy**
- Performing detailed **Exploratory Data Analysis (EDA)**
- Visualizing trends and distributions
- Building and interpreting **linear regression models** (statsmodels + scikit-learn)

The focus is not on building a perfect prediction model, but rather on understanding **how regression works**, how to evaluate its assumptions, and why **real-world market data often violates linearity**.

---

## 🎯 Learning Goals / Achievements

### ✔️ 1. Exploratory Data Analysis (EDA)
This is the core part of the project.  
Key values:
- handle missing data  
- detect inconsistencies  
- filter and transform columns  
- examine correlations  
- visualize relationships  
- recognize when real-world data deviates from clean theoretical assumptions  

EDA was the **main goal and biggest takeaway** from the project.

---

### ✔️ 2. Understanding Linear Regression
The notebook includes several regression models built using:

- **statsmodels** (interpretation, coefficients, p-values)
- **scikit-learn** (train/test evaluation)

Key insights:
- regression can capture **general trends**,  
- but its predictive power on complex market data is limited,  
- multicollinearity and skewed distributions strongly affect model quality,  
- and not every dataset is well-suited for a linear model.

Learning these limitations was an important part of the project.

---

### ✔️ 3. Working With Python Data Science Tools
The project strengthened my skills in:
- `pandas`
- `numpy`
- `matplotlib` / `seaborn`
- `requests`
- `statsmodels`
- `scikit-learn`

---

## 🔍 Dataset

Data was collected from a public Steam API using Python's `requests` library and stored in `CSV` format for further analysis.

The dataset includes:
- game prices  
- number of reviews  
- players and engagement metrics  
- ownership ranges (transformed into log-scale for analysis)

---

## 📈 Key Takeaways

- Linear regression works reasonably well for capturing **broad market trends**, such as  
  *“more reviews → more owners”*.
- However, Steam data is highly heterogeneous, nonlinear, and affected by many unobserved factors.
- As a result, the regression model explains only part of the variation, which is expected.
- The purpose of this project is to **learn**, not to build production-level predictions.
- The notebook represents one of my **first milestone projects** in data analytics.

---

## 🧩 Future Work

This repository may evolve as I continue learning.  
Possible extensions:

- trying non-linear models (e.g., Random Forest, Gradient Boosting),
- building richer feature sets,
- adding time-series components,
- or analyzing metadata such as genres and tags.



