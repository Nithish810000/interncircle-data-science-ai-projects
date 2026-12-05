from pathlib import Path
import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Titanic Survival Explorer", page_icon="🚢", layout="centered")

@st.cache_resource
def load_model():
    return joblib.load(Path(__file__).with_name("titanic_survival_pipeline.joblib"))

model = load_model()
st.title("🚢 Titanic Survival Explorer")
st.caption("Educational Decision Tree demo — no personal data is stored.")
st.info("This predicts patterns in a historical dataset. It is not a statement about any real person and must not be used for safety decisions.")

with st.form("passenger"):
    col1, col2 = st.columns(2)
    with col1:
        pclass = st.selectbox("Passenger class", [1, 2, 3], index=2)
        sex = st.selectbox("Sex recorded in dataset", ["female", "male"])
        age = st.slider("Age", 0.5, 80.0, 29.0, 0.5)
        fare = st.slider("Fare paid", 0.0, 520.0, 32.0, 1.0)
    with col2:
        sibsp = st.slider("Siblings / spouses aboard", 0, 8, 0)
        parch = st.slider("Parents / children aboard", 0, 6, 0)
        embarked = st.selectbox("Embarkation port", ["S", "C", "Q"], format_func=lambda x: {"S":"Southampton", "C":"Cherbourg", "Q":"Queenstown"}[x])
    submitted = st.form_submit_button("Predict", use_container_width=True)

if submitted:
    row = pd.DataFrame([{"pclass": pclass, "sex": sex, "age": age, "sibsp": sibsp, "parch": parch, "fare": fare, "embarked": embarked}])
    probability = float(model.predict_proba(row)[0, 1])
    label = "survival pattern" if probability >= .5 else "non-survival pattern"
    st.metric("Estimated survival probability", f"{probability:.1%}")
    st.progress(probability)
    st.success(f"The model classifies this input as a **{label}**.")
    st.dataframe(row, hide_index=True, use_container_width=True)

st.divider()
st.markdown("**Model card:** depth-limited Decision Tree trained on the public seaborn Titanic dataset. Missing values are imputed inside a Scikit-Learn pipeline; categorical values are one-hot encoded. See the repository for accuracy, confusion matrix and limitations.")
