import pandas as pd
import numpy as np
import joblib
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import classification_report
import os

# ── Load original unbalanced data ─────────────────────────────
df = pd.read_csv('data/f1_laps_clean.csv')
print(f"Total rows: {len(df)}")
print(f"Pit laps: {df['Pitted'].sum()}, Non-pit: {(df['Pitted']==0).sum()}")

features = ['TyreLife', 'LapDelta', 'CompoundCode', 'LapNumber']
X = df[features]
y = df['Pitted']

# ── Train/test split ───────────────────────────────────────────
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
print(f"Train rows: {len(X_train)}, Test rows: {len(X_test)}")

# ── Model 1: Logistic Regression ───────────────────────────────
print("\n--- Logistic Regression ---")
scaler = StandardScaler()
X_train_sc = scaler.fit_transform(X_train)
X_test_sc = scaler.transform(X_test)

lr = LogisticRegression(class_weight='balanced', max_iter=1000)
lr.fit(X_train_sc, y_train)
print(classification_report(y_test, lr.predict(X_test_sc)))

# ── Model 2: Random Forest with class_weight ───────────────────
print("\n--- Random Forest ---")
rf = RandomForestClassifier(
    n_estimators=200,
    class_weight='balanced_subsample',
    max_depth=10,
    min_samples_leaf=5,
    random_state=42
)
rf.fit(X_train, y_train)
print(classification_report(y_test, rf.predict(X_test)))

# ── Feature Importance ─────────────────────────────────────────
print("\n--- Feature Importance ---")
for name, score in zip(features, rf.feature_importances_):
    print(f"{name}: {round(score, 3)}")

# ── Quick sanity check ─────────────────────────────────────────
print("\n--- Sanity Check ---")
test_cases = pd.DataFrame([
    {'TyreLife': 20, 'LapDelta': 8.0,  'CompoundCode': 0, 'LapNumber': 25},  # old softs → PIT
    {'TyreLife': 5,  'LapDelta': 0.5,  'CompoundCode': 0, 'LapNumber': 10},  # fresh softs → STAY
    {'TyreLife': 30, 'LapDelta': 10.0, 'CompoundCode': 2, 'LapNumber': 40},  # old hards → PIT
    {'TyreLife': 12, 'LapDelta': 2.0,  'CompoundCode': 1, 'LapNumber': 20},  # mid mediums → STAY
])

labels = [
    "Old softs heavy deg → should PIT",
    "Fresh softs low deg → should STAY",
    "Old hards heavy deg → should PIT",
    "Mid mediums low deg → should STAY",
]

probs = rf.predict_proba(test_cases)[:, 1]
for label, prob in zip(labels, probs):
    decision = "PIT" if prob > 0.5 else "STAY OUT"
    print(f"{label}: {decision} ({round(prob*100, 1)}%)")

# ── Save ───────────────────────────────────────────────────────
os.makedirs('models', exist_ok=True)
joblib.dump(rf, 'models/pit_model.pkl')
joblib.dump(scaler, 'models/scaler.pkl')
print("\nModels saved to models/")