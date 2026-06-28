import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_squared_error
import pickle
import os


# =========================
# 0. BASE PATH FIX (SAFE)
# =========================
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_DIR = os.path.join(BASE_DIR, "models_output")


# =========================
# 1. GENERATE DATASET (MOCK DATA)
# =========================
np.random.seed(42)

data = pd.DataFrame({
    "study_hours": np.random.randint(1, 10, 200),
    "attendance": np.random.randint(50, 100, 200),
    "assignment_completion": np.random.randint(50, 100, 200),
    "sleep_hours": np.random.randint(4, 10, 200),
    "social_media_hours": np.random.randint(1, 8, 200),
    "exercise_hours": np.random.randint(0, 5, 200),
    "family_support": np.random.randint(1, 3, 200),
    "discipline": np.random.randint(1, 3, 200),
})


# =========================
# 2. TARGET (PERFORMANCE SCORE)
# =========================
data["performance"] = (
    data["study_hours"] * 5 +
    data["attendance"] * 0.3 +
    data["assignment_completion"] * 0.4 +
    data["sleep_hours"] * 2 -
    data["social_media_hours"] * 2 +
    data["exercise_hours"] * 1.5 +
    data["family_support"] * 5 +
    data["discipline"] * 5
)


# =========================
# 3. FEATURES / TARGET SPLIT
# =========================
X = data.drop("performance", axis=1)
y = data["performance"]


# =========================
# 4. TRAIN / TEST SPLIT
# =========================
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)


# =========================
# 5. MODEL TRAINING
# =========================
model = RandomForestRegressor(
    n_estimators=150,   # improved accuracy
    random_state=42
)

model.fit(X_train, y_train)


# =========================
# 6. EVALUATION
# =========================
preds = model.predict(X_test)

mse = mean_squared_error(y_test, preds)

print(f"Model MSE: {round(mse, 4)}")


# =========================
# 7. SAVE MODEL (CLEAN PATH)
# =========================
os.makedirs(MODEL_DIR, exist_ok=True)

model_path = os.path.join(MODEL_DIR, "model.pkl")

with open(model_path, "wb") as f:
    pickle.dump(model, f)

print(f"Model saved successfully at: {model_path}")