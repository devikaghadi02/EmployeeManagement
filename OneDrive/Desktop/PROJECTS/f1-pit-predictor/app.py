import streamlit as st
import joblib
import numpy as np

#Load model 
model = joblib.load('models/pit_model.pkl')

#Page config 
st.set_page_config(page_title="F1 Pit Stop Predictor", page_icon="🏎️")

# Header 
st.title("F1 Pit Stop Strategy Predictor")
st.markdown("Simulate what a real F1 strategy engineer sees — should the driver pit this lap?")
st.divider()

# Inputs 
col1, col2 = st.columns(2)

with col1:
    tyre_age   = st.slider("Tyre Age (laps)", min_value=1, max_value=50, value=15)
    lap_number = st.slider("Current Lap", min_value=1, max_value=70, value=30)

with col2:
    lap_delta = st.number_input(
    "Lap Delta — seconds slower than best", 
    min_value=0.0, max_value=30.0, value=7.0, step=0.5
)
    compound   = st.selectbox("Tyre Compound", ["SOFT", "MEDIUM", "HARD"])

st.divider()

# Compound encoding 
compound_map = {"SOFT": 0, "MEDIUM": 1, "HARD": 2}
compound_code = compound_map[compound]

# Prediction 
X_input = np.array([[tyre_age, lap_delta, compound_code, lap_number]])
prob_pit = model.predict_proba(X_input)[0][1]
prob_stay = 1 - prob_pit

#Output
if prob_pit > 0.5:
    st.error(f"PIT THIS LAP")
    st.metric(label="Confidence to Pit", value=f"{prob_pit*100:.1f}%")
else:
    st.success(f"STAY OUT")
    st.metric(label="Confidence to Stay Out", value=f"{prob_stay*100:.1f}%")

st.divider()

# Context panel 
st.subheader("What the model sees")
col3, col4, col5, col6 = st.columns(4)
col3.metric("Tyre Age", f"{tyre_age} laps")
col4.metric("Lap Delta", f"+{lap_delta:.1f}s")
col5.metric("Compound", compound)
col6.metric("Lap Number", f"{lap_number}")

st.divider()

# Strategy tip 
st.subheader("Strategy Context")
if tyre_age < 10:
    st.info("Tyres are fresh — degradation not yet a factor.")
elif tyre_age < 25:
    st.warning("Tyres entering the degradation window. Monitor closely.")
else:
    st.error("Tyres are heavily worn. Pit window is open.")