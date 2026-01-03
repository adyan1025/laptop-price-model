import streamlit as st
import pandas as pd
import joblib

model = joblib.load("laptop_price_model.pkl")
model_columns = joblib.load("model_columns.pkl")

st.title("Laptop Price Predictor (USD)")

company = st.selectbox("Company", ["Apple", "Dell", "HP", "Lenovo", "Acer", "Asus", "MSI", "Samsung", "Razer", "Toshiba", "Huawei", "Xiaomi"])
typename = st.selectbox("Type", ["Ultrabook", "Notebook", "Gaming", "2 in 1 Convertible", "Workstation"])
cpu_brand = st.selectbox("CPU Brand", ["Intel", "AMD", "Samsung"])
gpu = st.selectbox("GPU", ["Intel", "Nvidia", "AMD"])
os = st.selectbox("Operating System", ["Windows", "macOS", "Linux", "No OS", "Chrome OS"])
inches = st.number_input("Screen Size (inches)", 10.0, 20.0, 15.6)
ram = st.number_input("RAM (GB)", 2, 64, 8)
weight = st.number_input("Weight (kg)", 0.5, 5.0, 2.0)

if st.button("Predict Price"):
    input_data = {
        "Inches": inches,
        "Ram": ram,
        "Weight": weight
    }

    input_df = pd.DataFrame([input_data])

    categorical_cols = ["Company", "TypeName", "Gpu", "OpSys", "CpuBrand"]

    for col in categorical_cols:
        input_df[col] = 0

    input_df[f"Company_{company}"] = 1 if f"Company_{company}" in model_columns else 0
    input_df[f"TypeName_{typename}"] = 1 if f"TypeName_{typename}" in model_columns else 0
    input_df[f"Gpu_{gpu}"] = 1 if f"Gpu_{gpu}" in model_columns else 0
    input_df[f"OpSys_{os}"] = 1 if f"OpSys_{os}" in model_columns else 0
    input_df[f"Cpu_Brand_{cpu_brand}"] = 1 if f"Cpu_Brand_{cpu_brand}" in model_columns else 0

    for col in model_columns:
        if col not in input_df.columns:
            input_df[col] = 0

    input_df = input_df[model_columns]
    predicted_price = model.predict(input_df)[0]
    predicted_price = round(predicted_price, 2)

    st.success(f"Predicted Laptop Price: ${predicted_price} USD")