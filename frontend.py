# LIb 
import joblib    # to load the model and scaler
import pandas as pd    # receive the user input in DF format
import streamlit as st   # To build frontend
from pathlib import Path   # help to access the files in folder

# BASE = prj_code
BASE = Path(__file__).parent    # to get the path of parent folder

# download the model using joblib
model = joblib.load(BASE/"artifact"/"model.joblib")

# download the scaler_data & cols_to_scale using joblib
scaler_data = joblib.load(BASE/"artifact"/"scaler.joblib")  

scaler = scaler_data["scaler"]
scale_cols = scaler_data["cols_to_scale"]

    

categories = {
    "Gender" : {'Male' :0, 'Female' :1},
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

st.title("PremiumSense")

st.subheader("Smart Life Insurance Premium Estimator")
# receive the user data
with st.form("input"):
    age = st.number_input("Age", min_value = 18, max_value = 100,value = 20)
    region = st.selectbox("Region", categories["Region"])
    dependencies = st.number_input("Number Of Dependants", min_value = 0, max_value = 5,value = 0)
    bmi = st.selectbox("BMI Category",categories["BMI_Category"])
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
    st.success(f"premium need to Pay: {predicted_premium}")