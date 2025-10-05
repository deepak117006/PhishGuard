# phish_model.py
import os
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import joblib

CSV_NAME = "phishing_dataset.csv"
MODEL_NAME = "phish_model.pkl"

def create_dummy_dataset(path):
    print("No dataset found — creating a small dummy dataset for demo purposes.")
    data = {
        "url_length": [54, 85, 120, 20, 200, 40, 90, 130, 22, 180],
        "https": [1, 0, 1, 1, 0, 1, 0, 1, 1, 0],
        "num_dots": [2, 5, 10, 1, 15, 2, 6, 12, 1, 14],
        "num_hyphens": [0,1,2,0,3,0,1,2,0,3],
        "num_at": [0,0,0,0,1,0,0,0,0,1],
        # target column named "phishing" (1 = phishing, 0 = safe)
        "phishing":   [0,1,0,0,1,0,1,1,0,1]
    }
    df = pd.DataFrame(data)
    df.to_csv(path, index=False)
    print(f"Dummy dataset saved to {path}")

def load_dataset(path):
    if not os.path.exists(path):
        create_dummy_dataset(path)
    df = pd.read_csv(path)
    print("Dataset columns:", list(df.columns))
    return df

def prepare_data(df):
    # Accept either 'label' or 'phishing' or 'target' as the target column
    target_candidates = ["label", "phishing", "target", "is_phishing", "Result"]
    target_col = None
    for c in target_candidates:
        if c in df.columns:
            target_col = c
            break
    if target_col is None:
        raise ValueError("No target column found. Dataset must contain one of: " + ", ".join(target_candidates))

    X = df.drop(columns=[target_col])
    y = df[target_col]
    return X, y

def train_and_save(X, y, model_path):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    joblib.dump(model, model_path)
    print(f"Model trained and saved to {model_path}")
    # Quick accuracy print
    acc = model.score(X_test, y_test) if len(X_test) > 0 else None
    print("Test accuracy:", acc)

if __name__ == "__main__":
    df = load_dataset(CSV_NAME)
    X, y = prepare_data(df)
    train_and_save(X, y, MODEL_NAME)
