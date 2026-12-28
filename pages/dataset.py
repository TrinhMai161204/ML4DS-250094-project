import streamlit as st
import pandas as pd

numeric_columns = [
    "enrollee_id",
    "city_development_index",
    "training_hours",
    "target"
]

categorical_columns = [
    "gender",
    "relevent_experience",
    "enrolled_university",
    "education_level",
    "major_discipline",
    "experience",
    "company_size",
    "company_type",
    "last_new_job"
]


# Load dataset
def load_dataset(file):
    return pd.read_csv(file)


# Validate column data types
def validate_dataset(df):
    results = {}

    for col in numeric_columns:
        results[col] = (
            col in df.columns
            and pd.api.types.is_numeric_dtype(df[col])
        )

    for col in categorical_columns:
        results[col] = (
            col in df.columns
            and df[col].dropna().map(
                lambda x: isinstance(x, str)
            ).all()
        )

    return results


# Calculate dataset statistics
def dataset_statistics(df):
    return {
        "Number of records": len(df),
        "Number of columns": len(df.columns),
        "Number of features": len(df.columns) - 2,
        "Numerical columns": len(
            df.select_dtypes(include="number").columns
        ),
        "Categorical columns": len(
            df.select_dtypes(exclude="number").columns
        ),
        "Missing values": int(df.isnull().sum().sum()),
        "Duplicate rows": int(df.duplicated().sum())
    }


# Streamlit page
def dataset_show():
    st.header("Step 1. Dataset Loading")

    file = st.file_uploader("Upload CSV dataset", type=["csv"])

    if file is not None:
        df = load_dataset(file)

        st.subheader("Data Type Validation")
        results = validate_dataset(df)
        st.write(results)

        if not all(results.values()):
            st.error("Dataset validation failed.")
            return

        st.session_state["df"] = df
        st.success("Dataset loaded and validated successfully.")

    if "df" in st.session_state:
        df = st.session_state["df"]

        st.subheader("Dataset Preview")
        st.dataframe(df)

        st.subheader("Dataset Statistics")
        st.write(dataset_statistics(df))