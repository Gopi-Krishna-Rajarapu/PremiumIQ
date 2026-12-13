# LIb 
import joblib    # to load the model and scaler
import pandas as pd    # receive the user input in DF format
import streamlit as st   # To build frontend
from pathlib import Path   # help to access the files in folder

APP_NAME = "PremiumIQ"
INSURANCE_TYPE = "Health"

# BASE = prj_code
BASE = Path(__file__).parent    # to get the path of parent folder

# download the model using joblib
@st.cache_resource
def load_artifacts():
    model = joblib.load(BASE / "artifact" / "model.joblib")
    # download the scaler_data & cols_to_scale using joblib
    data = joblib.load(BASE / "artifact" / "scaler.joblib")
    return model, data["scaler"], data["cols_to_scale"]
try:
    model, scaler, scale_cols = load_artifacts()
except FileNotFoundError:
    st.error("Missing files: put model.joblib and scaler.joblib inside the 'artifact' folder.")
    st.stop()

# scaler = scaler_data["scaler"]
# scale_cols = scaler_data["cols_to_scale"]    

categories = {
    "Gender" : {'Male' :1, 'Female' :0},
    "Insurance_Plan" : {'Bronze': 0 , 'Silver': 1, 'Gold' : 2},
    "Region" : {'Northeast': 0,'Northwest' : 1, 'Southeast':2, 'Southwest':3},
    "BMI_Category" : {'Normal': 0 , 'Obesity' : 1, 'Overweight' : 2, 'Underweight' : 3},
    "Medical History" : {                                         
     'Diabetes' : 6, 
     'High blood pressure':6,
     'No Disease' : 0 ,
     'Thyroid' : 5,                
     'Heart disease' : 8,
     'High blood pressure & Heart disease' : 14,
     'Diabetes & Thyroid' : 11,
     'Diabetes & Heart disease' : 14,
    'Diabetes & High blood pressure' : 12},
    "Smoking_Status" :  {'No Smoking': (0,0),        'Regular': (0,1),     'Occasional':(1,0)},
    "Employment_Status" : {'Salaried' : (1,0), 'Self-Employed' : (0,1), 'Freelancer' : (0,0)}
}

st.set_page_config(page_title=APP_NAME, page_icon="🛡️")

st.title("PremiumIQ")



st.subheader(f"Smart {INSURANCE_TYPE} Insurance Premium Estimator")

#  BMI calculator
def bmi_from_height_weight(height_cm, weight_kg):
    """Return (BMI value, category) using standard cut-offs."""
    bmi = weight_kg / ((height_cm / 100) ** 2)
    if bmi < 18.5:
        return bmi, "Underweight"
    if bmi < 25:
        return bmi, "Normal"
    if bmi < 30:
        return bmi, "Overweight"
    return bmi, "Obesity"


with st.expander("Not sure of the BMI category? Calculate it"):
    col_h, col_w = st.columns(2)
    height = col_h.number_input("Height (cm)", min_value=120, max_value=220, value=170)
    weight = col_w.number_input("Weight (kg)", min_value=30, max_value=200, value=70)
    bmi_value, bmi_category = bmi_from_height_weight(height, weight)
    st.write(f"BMI **{bmi_value:.1f}**: category **{bmi_category}**")
    if st.button("Use this category"):
        st.session_state["bmi_cat"] = bmi_category   # fills the dropdown below


# receive the user data
with st.form("input"):
    age = st.number_input("Age", min_value = 18, max_value = 100,value = 20)
    region = st.selectbox("Region", categories["Region"])
    dependencies = st.number_input("Number Of Dependants", min_value = 0, max_value = 5,value = 0)
    bmi = st.selectbox("BMI Category", categories["BMI_Category"], key="bmi_cat")
    income = st.number_input("Income in lakhs", min_value = 1, max_value= 100, value = 10)
    history = st.selectbox("Medical History", categories["Medical History"])
    plan = st.selectbox("Insurance Plan", categories["Insurance_Plan"])
    gender = st.selectbox("Gender", categories["Gender"])
    # smoking = st.selectbox("Smoking", categories["Smoking_Status"])
    smoking = st.selectbox("Smoking Status", categories["Smoking_Status"])
    employment = st.selectbox("Employee Status", categories["Employment_Status"])
    submitted = st.form_submit_button("Submit the details")


# Conv the user input into DataFrame format such a way that your ML Model understand it

if submitted:
    data_df= pd.DataFrame([{
        "Age": age,
        "Region": categories["Region"][region],
        "Number Of Dependants" : dependencies,
        "BMI_Category" : categories["BMI_Category"][bmi],
        'Income_Lakhs' : income,
        'Medical History' : categories["Medical History"][history],
        "Insurance_Plan" : categories["Insurance_Plan"][plan],
        'Smoking_Status_Occasional' : categories["Smoking_Status"][smoking][0],
        'Smoking_Status_Regular' : categories["Smoking_Status"][smoking][1],
        'Gender_Male' : categories["Gender"][gender],
        "Employment_Status_Salaried" : categories["Employment_Status"][employment][0],
        "Employment_Status_Self-Employed" : categories["Employment_Status"][employment][1]

    }])

    data_df[scale_cols] = scaler.transform(data_df[scale_cols])
    predicted_premium = model.predict(data_df)

   
    # Annual, monthly and quarterly premium 
    premium = float(predicted_premium[0])
    st.success(f"Estimated annual premium: ₹ {premium:,.0f}")
    col_year, col_month, col_quarter = st.columns(3)
    col_year.metric("Annual", f"₹ {premium:,.0f}")
    col_month.metric("Monthly", f"₹ {premium / 12:,.0f}")
    col_quarter.metric("Quarterly", f"₹ {premium / 4:,.0f}")
    st.caption("This is an estimate, not an official quote.")
