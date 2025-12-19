import streamlit as st
import pandas as pd
import joblib

# ================================
# Load the saved model
# ================================
@st.cache_resource
def load_model():
    model = joblib.load(
        r"C:\Users\ADMIN\OneDrive\Documents\Data science\PROJECT_AISPRY\Smart Accident Risk Classification using Trafic signal and Signal data\random_forest_model.pkl"
    )
    return model

model = load_model()

# ================================
# Streamlit App UI
# ================================
st.title("Smart Accident Risk Prediction")

st.write("Upload a **CSV file** to predict accident occurrence:")

# File uploader
uploaded_file = st.file_uploader("Choose a CSV file", type="csv")

if uploaded_file is not None:
    # Read uploaded test data
    test_data = pd.read_csv(uploaded_file)
    
    st.write("Test Data Preview:")
    st.dataframe(test_data.head())

    # ✅ Add missing engineered features before prediction
    if "timestamp" in test_data.columns:
        test_data["timestamp"] = pd.to_datetime(test_data["timestamp"], errors="coerce")
        test_data["month"] = test_data["timestamp"].dt.month
        test_data["is_weekend"] = test_data["timestamp"].dt.dayofweek >= 5

    # Prediction button
    if st.button("Predict Accidents"):
        try:
            # Make predictions
            predictions = model.predict(test_data)

            # Convert 0 → "No", 1 → "Yes"
            test_data["predicted_accident_occurred"] = ["Yes" if p == 1 else "No" for p in predictions]

            #  Show only location_id + prediction (if available)
            if "location_id" in test_data.columns:
                result = test_data[["location_id", "predicted_accident_occurred"]]
            else:
                result = test_data[["predicted_accident_occurred"]]

            #  Show results in Streamlit
            st.success("Prediction completed!")
            st.write("Predictions:")
            st.dataframe(result.head())

            #  Download option
            csv = result.to_csv(index=False).encode()
            st.download_button(
                " Download Predictions as CSV", 
                data=csv, 
                file_name="predictions.csv", 
                mime="text/csv"
            )

        except Exception as e:
            st.error(f" Error during prediction: {e}")
