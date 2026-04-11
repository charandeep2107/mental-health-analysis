import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

st.title("🧠 Mental Health Analysis Dashboard")

# -------------------------------
# INPUT FORM
# -------------------------------
st.header("📋 Enter Your Details")

age = st.number_input("Age", 15, 30)

gender = st.selectbox("Gender", ["Male", "Female", "Other"])

year = st.selectbox("Year", ["1st Year", "2nd Year", "3rd Year", "4th Year"])

sleep = st.selectbox("Sleep Hours", ["<5", "5-6", "6-7", "7-8", ">8"])

exercise = st.selectbox("Exercise", ["Yes", "No"])

pressure = st.selectbox("Academic Pressure", ["Yes", "Sometimes", "No"])

stress = st.selectbox("Stress Level", ["Never","Rarely","Sometimes","Often","Always"])

anxiety = st.selectbox("Anxiety Level", ["Never","Rarely","Sometimes","Often","Always"])

# -------------------------------
# BUTTON
# -------------------------------
if st.button("Analyze"):

    # Create dataframe
    data = {
        "Sleep": [sleep],
        "Exercise": [exercise],
        "Pressure": [pressure],
        "Stress": [stress],
        "Anxiety": [anxiety]
    }

    df = pd.DataFrame(data)

    # Mapping
    map_val = {"Never":1,"Rarely":2,"Sometimes":3,"Often":4,"Always":5}
    df["Stress_Num"] = df["Stress"].map(map_val)
    df["Anxiety_Num"] = df["Anxiety"].map(map_val)

    st.success("Analysis Generated!")

    # -------------------------------
    # GRAPHS
    # -------------------------------

    st.subheader("📊 Dashboard")

    fig, axs = plt.subplots(2, 2, figsize=(10,8))

    # Stress
    axs[0,0].bar(["Stress"], df["Stress_Num"])
    axs[0,0].set_title("Stress Level")

    # Anxiety
    axs[0,1].bar(["Anxiety"], df["Anxiety_Num"])
    axs[0,1].set_title("Anxiety Level")

    # Pie - Exercise
    axs[1,0].pie(df["Exercise"].value_counts(), labels=df["Exercise"].unique(), autopct="%1.1f%%")
    axs[1,0].set_title("Exercise")

    # Pie - Pressure
    axs[1,1].pie(df["Pressure"].value_counts(), labels=df["Pressure"].unique(), autopct="%1.1f%%")
    axs[1,1].set_title("Academic Pressure")

    st.pyplot(fig)

    # -------------------------------
    # INSIGHTS
    # -------------------------------
    st.subheader("📌 Insights")

    if df["Stress_Num"][0] >= 4:
        st.warning("High Stress Detected ⚠️")
    else:
        st.success("Stress is manageable ✅")

    if df["Anxiety_Num"][0] >= 4:
        st.warning("High Anxiety Detected ⚠️")
