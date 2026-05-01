import streamlit as st
import pickle
import pandas as pd

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(page_title="Laptop Price Predictor", layout="wide")

# ---------------- STYLE ---------------- #
st.markdown("""
<style>
.stApp {
    background-color: #0E1117;
    color: white;
}
.stButton>button {
    background-color: #4CAF50;
    color: white;
    font-size: 18px;
    border-radius: 10px;
    padding: 10px 20px;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ---------------- #
st.markdown("""
# 💻 Laptop Price Predictor
### Get AI-based estimated laptop price instantly
""")

# ---------------- LOAD MODEL ---------------- #
model = pickle.load(open("laptop_price_model.pkl", "rb"))
columns = pickle.load(open("model_columns.pkl", "rb"))

# ---------------- INPUT UI ---------------- #
col1, col2 = st.columns(2)

with col1:
    company = st.selectbox("Company", ["Dell", "HP", "Lenovo", "Asus", "Acer", "MSI", "Apple"])
    ram = st.selectbox("RAM (GB)", [4, 8, 16, 32, 64])
    weight = st.slider("Weight (kg)", 0.8, 3.0, 1.5)
    cpu = st.selectbox("CPU Type", ["i3", "i5", "i7", "Other"])

with col2:
    ppi = st.slider("PPI", 90, 300, 150)
    ssd = st.selectbox("SSD (GB)", [0, 128, 256, 512, 1000, 2000])
    hdd = st.selectbox("HDD (GB)", [0, 500, 1000, 2000])
    gpu = st.selectbox("GPU Brand", ["Intel", "AMD", "NVIDIA"])

touch = st.selectbox("Touchscreen", [0, 1])
ips = st.selectbox("IPS Display", [0, 1])

# ---------------- PREDICTION ---------------- #
if st.button("🚀 Predict Price"):

    # Create dataframe with same columns
    input_df = pd.DataFrame(columns=columns)
    input_df.loc[0] = 0

    # 🔥 FIX: allow float + int safely
    input_df = input_df.astype(float)

    # Fill numerical values
    input_df.at[0, 'Inches'] = 15.0
    input_df.at[0, 'TouchScreen'] = touch
    input_df.at[0, 'Ips'] = ips
    input_df.at[0, 'ppi'] = ppi
    input_df.at[0, 'Dedicated_Gpu'] = 1 if gpu != "Intel" else 0
    input_df.at[0, 'Ram_GB'] = ram
    input_df.at[0, 'Weight_kg'] = weight
    input_df.at[0, 'SSD'] = ssd
    input_df.at[0, 'HDD'] = hdd

    # Encode categorical
    if f"Company_{company}" in input_df.columns:
        input_df.at[0, f"Company_{company}"] = 1

    if f"CPU_Type_{cpu}" in input_df.columns:
        input_df.at[0, f"CPU_Type_{cpu}"] = 1

    if f"GPU_Brand_{gpu}" in input_df.columns:
        input_df.at[0, f"GPU_Brand_{gpu}"] = 1

    # Predict (Euro)
    prediction = model.predict(input_df)[0]

    # Convert to INR
    price_inr = prediction * 90

    # Display result
    st.markdown(f"""
    <div style='background-color:#1c1f26;padding:25px;border-radius:12px;text-align:center'>
        <h2>💰 Estimated Price</h2>
        <h1 style='color:#4CAF50;'>₹ {round(price_inr,2)}</h1>
        <p style='color:gray;font-size:18px;'>≈ € {round(prediction,2)}</p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- SIDEBAR ---------------- #
st.sidebar.title("📌 About")

st.sidebar.info("""
This app predicts laptop price using Machine Learning.

🔧 Features:
- RAM
- Storage
- CPU & GPU
- Display (PPI)
- Weight

⚙ Built with:
- Python
- XGBoost
- Streamlit

Created By Aayush Ingle
""")