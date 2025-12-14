import streamlit as st
import altair as alt
import pandas as pd
from predict import (
    predict_liver_disease,
    predict_kidney_disease,
    predict_parkinson_disease
)

# ---------- BACKGROUND COLOR ----------
def set_bg_color(color):
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: {color};
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

st.set_page_config(page_title="Multi Disease Prediction", layout="centered")

st.title("🩺 Multi Disease Prediction 🧬")
st.caption("-- Developed by Ashwin 🪻")
st.markdown("---")

# ---------- PAGE BUTTONS ----------
col1, col2, col3 = st.columns(3)

with col1:
    liver_btn = st.button("🧡 Liver")
with col2:
    kidney_btn = st.button("🩸 Kidney")
with col3:
    park_btn = st.button("🧠 Parkinson")

if "page" not in st.session_state:
    st.session_state.page = None

if liver_btn:
    st.session_state.page = "liver"
elif kidney_btn:
    st.session_state.page = "kidney"
elif park_btn:
    st.session_state.page = "parkinson"

st.markdown("---")

# ---------- COMMON PROBABILITY CHART ----------
def show_probability_chart(prob):
    df = pd.DataFrame({
        "Result": ["No Disease", "Disease"],
        "Probability": [1 - prob, prob]
    })

    chart = (
        alt.Chart(df)
        .mark_bar(size=22)
        .encode(
            x=alt.X("Result:N", title=""),
            y=alt.Y("Probability:Q", scale=alt.Scale(domain=[0, 1])),
            color=alt.Color("Result:N", legend=None)
        )
    )

    st.subheader("Prediction Confidence")
    st.altair_chart(chart, use_container_width=True)

# ================= LIVER =================
if st.session_state.page == "liver":
    set_bg_color("#022018")

    st.subheader("Liver Inputs")
    st.caption("Normal ranges shown only for reference")

    age = st.number_input("Age", 0)
    gender = st.selectbox("Gender", ["Male", "Female"])
    tb = st.number_input("Total Bilirubin (0.1 - 1.2)")
    db = st.number_input("Direct Bilirubin (0.0 - 0.3)")
    alk = st.number_input("Alkaline Phosphotase (44 - 147)")
    alt_val = st.number_input("ALT (7 - 56)")
    ast = st.number_input("AST (10 - 40)")
    tp = st.number_input("Total Proteins (6.0 - 8.3)")
    alb = st.number_input("Albumin (3.5 - 5.0)")
    ratio = st.number_input("A/G Ratio (1.0 - 2.5)")

    gender_val = 1 if gender == "Female" else 0

    if st.button("Predict Liver Disease"):
        data = {
            "Age": age,
            "Gender": gender_val,
            "Total_Bilirubin": tb,
            "Direct_Bilirubin": db,
            "Alkaline_Phosphotase": alk,
            "Alamine_Aminotransferase": alt_val,
            "Aspartate_Aminotransferase": ast,
            "Total_Protiens": tp,
            "Albumin": alb,
            "Albumin_and_Globulin_Ratio": ratio
        }

        res, prob = predict_liver_disease(data)

        if res == 0:
            st.success("No Disease Detected")
        else:
            st.error("Disease Detected")

        st.write("Probability:", round(prob, 2))
        show_probability_chart(prob)

# ================= KIDNEY =================
elif st.session_state.page == "kidney":
    set_bg_color("#210303")

    st.subheader("Kidney Inputs")
    st.caption("Normal ranges shown only for reference")

    age = st.number_input("Age", 0)
    bp = st.number_input("Blood Pressure (80 - 120)")
    sg = st.number_input("Specific Gravity (1.005 - 1.025)")
    al = st.number_input("Albumin (0 - 5)")
    su = st.number_input("Sugar (0 - 5)")
    bgr = st.number_input("Blood Glucose Random (70 - 140)")
    bu = st.number_input("Blood Urea (7 - 20)")
    sc = st.number_input("Serum Creatinine (0.6 - 1.3)")
    sod = st.number_input("Sodium (135 - 145)")
    pot = st.number_input("Potassium (3.5 - 5.0)")
    hemo = st.number_input("Hemoglobin (13 - 17)")
    pcv = st.number_input("Packed Cell Volume (40 - 50)")
    wc = st.number_input("WBC Count (4000 - 11000)")
    rc = st.number_input("RBC Count (4.5 - 6.0)")
    rbc = st.selectbox("RBC (0=Normal, 1=Abnormal)", [0, 1])
    pc = st.selectbox("Pus Cell (0=Normal, 1=Abnormal)", [0, 1])
    pcc = st.selectbox("Pus Cell Clumps (0=No, 1=Yes)", [0, 1])
    ba = st.selectbox("Bacteria (0=No, 1=Yes)", [0, 1])
    htn = st.selectbox("Hypertension (0=No, 1=Yes)", [0, 1])
    dm = st.selectbox("Diabetes (0=No, 1=Yes)", [0, 1])
    cad = st.selectbox("Coronary Disease (0=No, 1=Yes)", [0, 1])
    appet = st.selectbox("Appetite (0=Good, 1=Poor)", [0, 1])
    pe = st.selectbox("Pedal Edema (0=No, 1=Yes)", [0, 1])
    ane = st.selectbox("Anemia (0=No, 1=Yes)", [0, 1])

    if st.button("Predict Kidney Disease"):
        data = {
            "age": age, "bp": bp, "sg": sg, "al": al, "su": su,
            "rbc": rbc, "pc": pc, "pcc": pcc, "ba": ba,
            "bgr": bgr, "bu": bu, "sc": sc, "sod": sod,
            "pot": pot, "hemo": hemo, "pcv": pcv,
            "wc": wc, "rc": rc, "htn": htn, "dm": dm,
            "cad": cad, "appet": appet, "pe": pe, "ane": ane
        }

        res, prob = predict_kidney_disease(data)

        if res == 0:
            st.success("No Disease Detected")
        else:
            st.error("Disease Detected")

        st.write("Probability:", round(prob, 2))
        show_probability_chart(prob)

# ================= PARKINSON =================
elif st.session_state.page == "parkinson":
    set_bg_color("#021F33")

    st.subheader("Parkinson Voice Inputs")
    st.caption("Normal ranges shown only for reference")

    inputs = {
        "MDVP:Fo(Hz)": st.number_input("Fo (85–260)", 0.0),
        "MDVP:Fhi(Hz)": st.number_input("Fhi (100–300)", 0.0),
        "MDVP:Flo(Hz)": st.number_input("Flo (65–200)", 0.0),
        "MDVP:Jitter(%)": st.number_input("Jitter % (0–1)", 0.0),
        "MDVP:Jitter(Abs)": st.number_input("Jitter Abs (0–0.01)", 0.0),
        "MDVP:RAP": st.number_input("RAP (0–0.05)", 0.0),
        "MDVP:PPQ": st.number_input("PPQ (0–0.05)", 0.0),
        "Jitter:DDP": st.number_input("DDP (0–0.15)", 0.0),
        "MDVP:Shimmer": st.number_input("Shimmer (0–0.3)", 0.0),
        "MDVP:Shimmer(dB)": st.number_input("Shimmer dB (0–1.5)", 0.0),
        "Shimmer:APQ3": st.number_input("APQ3 (0–0.05)", 0.0),
        "Shimmer:APQ5": st.number_input("APQ5 (0–0.05)", 0.0),
        "MDVP:APQ": st.number_input("APQ (0–0.05)", 0.0),
        "Shimmer:DDA": st.number_input("DDA (0–0.15)", 0.0),
        "NHR": st.number_input("NHR (0–0.05)", 0.0),
        "HNR": st.number_input("HNR (20–35)", 0.0),
        "RPDE": st.number_input("RPDE (0.3–0.6)", 0.0),
        "DFA": st.number_input("DFA (0.6–0.8)", 0.0),
        "spread1": st.number_input("Spread1 (-7 to -2)", 0.0),
        "spread2": st.number_input("Spread2 (0–0.5)", 0.0),
        "D2": st.number_input("D2 (1.5–3.5)", 0.0),
        "PPE": st.number_input("PPE (0–0.5)", 0.0),
    }

    if st.button("Predict Parkinson Disease"):
        res, prob = predict_parkinson_disease(inputs)

        if res == 0:
            st.success("No Disease Detected")
        else:
            st.error("Disease Detected")

        st.write("Probability:", round(prob, 2))
        show_probability_chart(prob)



# streamlit run c:/Users/Ashwin/Downloads/MDP/app.py