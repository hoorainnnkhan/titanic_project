import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

st.title("Titanic Feature Engineering Dashboard")

st.write(
    "This dashboard shows data visualization, feature engineering, "
    "correlation analysis, and feature scaling."
)

# Load dataset
df = pd.read_csv("Titanic-Dataset.csv")

st.subheader("Dataset Preview")
st.dataframe(df.head())

st.subheader("Dataset Information")
st.write("Rows:", df.shape[0])
st.write("Columns:", df.shape[1])
st.subheader("Survival Distribution")

fig, ax = plt.subplots()

sns.countplot(
    data=df,
    x="Survived",
    ax=ax
)

ax.set_title("Survival Distribution")
ax.set_xlabel("Survived")
ax.set_ylabel("Count")

st.pyplot(fig)
st.subheader("Age Distribution")

fig, ax = plt.subplots()

sns.histplot(
    data=df,
    x="Age",
    kde=True,
    ax=ax
)

ax.set_title("Age Distribution")
ax.set_xlabel("Age")
ax.set_ylabel("Count")

st.pyplot(fig)
st.subheader("Age vs Fare by Survival")

fig, ax = plt.subplots(figsize=(10, 6))

sns.scatterplot(
    data=df,
    x="Age",
    y="Fare",
    hue="Survived",
    ax=ax
)

ax.set_title("Age vs Fare by Survival")

st.pyplot(fig)
st.subheader("Correlation Matrix")

numeric_df = df.select_dtypes(include="number")

fig, ax = plt.subplots(figsize=(10, 6))

sns.heatmap(
    numeric_df.corr(),
    annot=True,
    cmap="coolwarm",
    ax=ax
)

ax.set_title("Feature Correlation Matrix")

st.pyplot(fig)
st.subheader("Feature Engineering")

# Create CabinKnown feature
df['CabinKnown'] = df['Cabin'].notna().astype(int)

st.write("CabinKnown Feature:")
st.dataframe(df[['Cabin', 'CabinKnown']].head(10))
st.subheader("Feature Scaling")

st.write(
    "Standardization was performed using StandardScaler "
    "and normalization was performed using MinMaxScaler."
)

st.write("Standardization:")
st.code("""
StandardScaler()
Mean ≈ 0
Standard Deviation ≈ 1
""")

st.write("Normalization:")
st.code("""
MinMaxScaler()
Values are scaled between 0 and 1
""")
st.subheader("Final Features")

features = [
    'Pclass',
    'Age',
    'SibSp',
    'Parch',
    'Fare',
    'Embarked_Q',
    'Embarked_S',
    'Sex_1',
    'CabinKnown'
]

st.write(features)