import streamlit as st
import pandas as pd
import pickle
from pathlib import Path
from sklearn.metrics import (
    precision_score, recall_score, f1_score
)

root = Path(__file__).resolve().parents[1]


# Load trained model
def load_model():
    with open(root / "model/model_dt.pkl", "rb") as f:
        return pickle.load(f)


# Single prediction
def single_prediction(model, record):
    return model.predict(pd.DataFrame([record]))[0]


# Dataset prediction and evaluation
def dataset_prediction(model, df):
    X = df.drop(columns=["enrollee_id", "target"])
    y = df["target"]

    predictions = model.predict(X)

    results = df.copy()
    results["prediction"] = predictions

    precision = precision_score(y, predictions, zero_division=0)
    recall = recall_score(y, predictions, zero_division=0)
    f1 = f1_score(y, predictions, zero_division=0)

    return results, precision, recall, f1


# Streamlit page
def prediction_show():
    st.header("Step 4. Data Prediction")

    model = load_model()
    st.success("Decision Tree model loaded successfully.")

    df = pd.read_csv(
        root / "data-notebook/data-employee-recruitment.csv"
    )

    # Single prediction
    st.subheader("Single Prediction")

    record = {}

    features = df.drop(columns=["enrollee_id", "target"])

    for col in features.columns:
        label = col.replace("_", " ").title()

        if col == "city_development_index":
            record[col] = st.number_input(
                label, 0.0, 1.0, 0.7, step=0.01
            )

        elif col == "training_hours":
            record[col] = st.number_input(
                label, min_value=0, value=70
            )

        else:
            record[col] = st.selectbox(
                label, sorted(df[col].unique())
            )

    if st.button("Predict"):
        prediction = single_prediction(model, record)

        if prediction == 1:
            st.success("Prediction: Looking for a job change.")
        else:
            st.info("Prediction: Not looking for a job change.")

    # Dataset prediction
    st.subheader("Dataset Prediction")

    if st.button("Predict Entire Dataset"):
        results, precision, recall, f1 = dataset_prediction(
            model, df
        )

        st.success(f"Predicted {len(results)} records.")

        c1, c2, c3 = st.columns(3)

        c1.metric("Precision", f"{precision:.4f}")
        c2.metric("Recall", f"{recall:.4f}")
        c3.metric("F1 Score", f"{f1:.4f}")

        st.dataframe(results)