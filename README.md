Employee Attrition Analysis

Project Overview

This project analyzes employee attrition using data analytics and machine learning techniques. The goal is to understand the factors associated with employees leaving an organization and develop predictive models to support HR decision-making.

Project Objectives

Analyze employee attrition patterns.

Explore relationships between employee characteristics and attrition.

Build and compare machine learning classification models.

Develop an interactive dashboard to present key findings.

Provide data-driven recommendations for HR decision-making.

Dataset

IBM HR Analytics Employee Attrition & Performance

1,470 records

35 columns

Target variable: Attrition

237 employees (16.1%) marked as leaving.

1,233 employees (83.9%) marked as staying.

Note: This is a synthetic educational dataset, not actual IBM employee records.

Tools and Technologies

Python

Pandas and NumPy

Matplotlib and Seaborn

Scikit-learn

Jupyter Notebook

Streamlit

Project Phases

Phase 1 – Problem Definition

Defined the business problem, project objectives, stakeholders, analytical questions, and dataset.

Phase 2 – Data Preparation and Exploratory Data Analysis

Performed data inspection, cleaning, descriptive statistics, and visualization.

Phase 3 – Machine Learning

Developed and evaluated:

Logistic Regression

Decision Tree

Random Forest

Balanced Random Forest

Phase 4 – Results and Dashboard

Interpreted the findings, developed recommendations, considered privacy and fairness, and implemented an interactive Streamlit dashboard.

Key Findings

Overall attrition rate: 16.1%.

Employees working overtime had a higher attrition rate.

Employees who left had a lower average monthly income.

Attrition patterns varied across departments.

These findings describe associations in the dataset and do not establish causation.

Course: 1404730 – Data Analytics (L1)
Institution: Alexandria University

Repository Contents

This repository contains the project notebooks, machine learning analysis, dashboard files, final report, and presentation.

Conclusion

The project demonstrates how data analytics and machine learning can help identify employee attrition patterns and support evidence-based HR decisions.

How to Run the Dashboard

The project includes an interactive dashboard developed using Streamlit.

Prerequisites

Python 3.9 or later

Required libraries listed in requirements.txt

Installation

Clone the repository:

git clone https://github.com/Omnia-ITAdmin/employee-attrition-analysis.git

Navigate to the project folder:

cd employee-attrition-analysis

Install the required libraries:

pip install -r requirements.txt

Run the Dashboard

Run the Streamlit application:

streamlit run dashboard_phase4.py

The dashboard will open in your default browser, usually at:

http://localhost:8501

Note: Make sure the required dataset and project files are available in the correct locations before running the dashboard.
