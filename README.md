# Titanic Feature Engineering & Data Visualization

## Project Overview

This project focuses on data visualization and feature engineering using the Titanic dataset.

The main objective is to explore relationships between features, create meaningful new features, encode categorical variables, and apply feature scaling techniques for machine learning.

## Dataset

The project uses the Titanic dataset containing passenger information such as:

- Passenger Class
- Age
- Sex
- Number of Siblings/Spouses
- Number of Parents/Children
- Fare
- Cabin
- Embarked Port
- Survival Status

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Streamlit

## Data Visualization

The project includes:

- Distribution plots
- Boxplots
- Correlation matrix
- Scatter plots
- Multivariate visualization
- Age vs Fare analysis by survival

## Feature Engineering

The following feature engineering techniques were implemented:

### CabinKnown

A binary feature was created from the Cabin column.

- 1 = Cabin information available
- 0 = Cabin information missing

### Encoding

Categorical variables were converted into numerical form using encoding techniques.

The following categorical features were encoded:

- Sex
- Embarked

## Feature Scaling

Two scaling techniques were implemented.

### Standardization

StandardScaler was used to standardize numerical features.

After standardization:

- Mean is approximately 0
- Standard deviation is approximately 1

### Normalization

MinMaxScaler was used to normalize numerical features into a range between 0 and 1.

## Correlation Analysis

A correlation matrix was created to analyze relationships between numerical features and identify relationships between different variables.

## Feature Engineering Pipeline

A Scikit-learn Pipeline was used to apply feature transformations consistently.

The pipeline helps prepare features for machine learning models and ensures that transformations are applied consistently to training and testing data.

## Train/Test Split

The dataset was divided into:

- 80% training data
- 20% testing data

The training data was used to fit the transformations, while the test data was used to evaluate the transformed features.

## Streamlit Dashboard

A Streamlit dashboard was created to present the project results interactively.

The dashboard includes:

- Dataset preview
- Dataset information
- Data visualizations
- Correlation analysis
- Feature engineering
- Feature scaling information

## How to Run Locally

Clone the repository:

```bash
git clone https://github.com/hoorainnnkhan/titanic_project.git
Move into the project folder:

cd titanic_project
Install the required libraries:

pip install -r requirements.txt

Run the Streamlit dashboard:

streamlit run app.py
Project Links
GitHub Repository

https://github.com/hoorainnnkhan/titanic_project

Live Streamlit Demo

https://titanicproject-47xnyrwvbgwebcmbptkch2.streamlit.app/

Learning Outcomes

Through this project, I learned how to:

Create meaningful data visualizations
Analyze feature correlations
Perform feature engineering
Encode categorical variables
Apply normalization and standardization
Use Scikit-learn pipelines
Prepare features for machine learning
Split data into training and testing sets
Build and deploy a Streamlit dashboard