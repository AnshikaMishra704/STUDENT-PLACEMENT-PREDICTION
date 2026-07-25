import streamlit as st
import pickle
import pandas as pd

# Load trained model
with open("Student-Placement-Prediction/model/model.pkl", "rb") as file:
    model = pickle.load(file)

# App Title
st.title("🎓 Student Placement Prediction System")
st.write("Enter student details below")

# Input Fields
age = st.number_input("Age", min_value=18, max_value=30, value=20)

gender = st.selectbox("Gender", ["Male", "Female"])

degree = st.selectbox(
    "Degree",
    ["B.Tech", "BCA", "MCA", "B.Sc"]
)

branch = st.selectbox(
    "Branch",
    ["ECE", "ME", "Civil", "CSE", "IT"]
)

cgpa = st.number_input(
    "CGPA",
    min_value=0.0,
    max_value=10.0,
    value=7.0
)

internships = st.number_input(
    "Internships",
    min_value=0,
    max_value=10,
    value=1
)

projects = st.number_input(
    "Projects",
    min_value=0,
    max_value=20,
    value=2
)

coding = st.number_input(
    "Coding Skills",
    min_value=0,
    max_value=100,
    value=60
)

communication = st.number_input(
    "Communication Skills",
    min_value=0,
    max_value=100,
    value=60
)

aptitude = st.number_input(
    "Aptitude Test Score",
    min_value=0,
    max_value=100,
    value=60
)

soft_skills = st.number_input(
    "Soft Skills Rating",
    min_value=0.0,
    max_value=10.0,
    value=7.0
)

certifications = st.number_input(
    "Certifications",
    min_value=0,
    max_value=20,
    value=1
)

backlogs = st.number_input(
    "Backlogs",
    min_value=0,
    max_value=20,
    value=0
)

# Prediction Button
if st.button("🔮 Predict Placement"):

    # Convert categorical values into numbers
    gender_value = 1 if gender == "Male" else 0

    degree_mapping = {
        "B.Tech": 0,
        "BCA": 1,
        "MCA": 2,
        "B.Sc": 3
    }

    branch_mapping = {
        "ECE": 0,
        "ME": 1,
        "Civil": 2,
        "CSE": 3,
        "IT": 4
    }

    degree_value = degree_mapping[degree]
    branch_value = branch_mapping[branch]

    # Create input data
    input_data = pd.DataFrame([[
        age,
        gender_value,
        degree_value,
        branch_value,
        cgpa,
        internships,
        projects,
        coding,
        communication,
        aptitude,
        soft_skills,
        certifications,
        backlogs
    ]])

    # Prediction
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.success("🎉 Student is likely to be PLACED!")
    else:
        st.error("❌ Student is likely to be NOT PLACED.")
