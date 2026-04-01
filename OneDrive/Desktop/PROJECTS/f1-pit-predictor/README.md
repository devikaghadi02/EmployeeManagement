# 🏎️ F1 Pit Stop Strategy Predictor

A machine learning model that predicts whether an F1 driver should pit or stay out, based on real telemetry data from the FastF1 API.

---

## Problem Statement

F1 pit stop strategy is one of the most high-stakes decisions in motorsport. 
Teams must decide in real time whether to pit based on tyre degradation, 
lap time delta, race position, and competitor behaviour. 
This project replicates that decision using real race data and a trained ML classifier.

---

## Dataset

- **Source:** FastF1 API (official F1 timing data)
- **Races:** 8 races across 2022–2024 seasons
- **Rows:** ~7,900 laps after cleaning
- **Features used:**
  - Tyre age (laps on current set)
  - Lap delta (seconds off driver's personal best)
  - Tyre compound (SOFT / MEDIUM / HARD)
  - Lap number

---

## Model

|        Model         | Precision (pit) | Recall (pit) | F1 (pit) |
|----------------------|-----------------|--------------|----------|
| Logistic Regression  | 0.12            | 0.81         | 0.21     |
| Random Forest        | 0.49            | 0.85         | 0.62     |

**Random Forest** was selected as the final model.

Key finding from feature importance:
- Lap Delta accounts for 68.7% of the decision
- Tyre Life accounts for 14.8%
- Compound type barely matters independently

---

## How to Run
```bash
# Clone the repo
git clone https://github.com/YOURUSERNAME/f1-pit-predictor.git
cd f1-pit-predictor

# Create virtual environment
python -m venv venv
source venv/Scripts/activate  # Windows Git Bash
pip install -r requirements.txt

# Collect data (takes 5-15 mins first run)
python data_collection.py

# Engineer features
python feature_engineering.py

# Train model
python model_training.py

# Run app
streamlit run app.py
```

---

## App Screenshot

