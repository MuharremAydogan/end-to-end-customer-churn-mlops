import pickle
import pandas as pd
import numpy as np
from pathlib import Path


class PredictionPipeline:
    def __init__(
        self,
        model_path: str = "artifacts/model_trainer/model.pkl",
        le_path: str = "artifacts/transformed_data/le.pkl",
        scaler_path: str = "artifacts/transformed_data/scaler.pkl",
    ):
        self.model_path = Path(model_path)
        self.le_path = Path(le_path)
        self.scaler_path = Path(scaler_path)

        self.model = self._load_pickle(self.model_path)
        self.le = self._load_pickle(self.le_path)
        self.scaler = self._load_pickle(self.scaler_path)

        self.cat_cols = ["Geography", "Gender", "Card Type"]
        self.num_cols = [
            "CreditScore", "Age", "Tenure", "Balance",
            "NumOfProducts", "HasCrCard", "IsActiveMember",
            "EstimatedSalary", "Complain", "Satisfaction Score", "Point Earned",
        ]
        self.feature_order = [
            "CreditScore", "Geography", "Gender", "Age", "Tenure",
            "Balance", "NumOfProducts", "HasCrCard", "IsActiveMember",
            "EstimatedSalary", "Complain", "Satisfaction Score",
            "Card Type", "Point Earned",
        ]

    @staticmethod
    def _load_pickle(path: Path):
        if not path.exists():
            raise FileNotFoundError(f"Artifact not found: {path}")
        with open(path, "rb") as f:
            return pickle.load(f)

    def preprocess(self, raw: dict) -> pd.DataFrame:

        df = pd.DataFrame([raw])[self.feature_order]

        for col in self.num_cols:
            df[col] = pd.to_numeric(df[col])


        for col in self.cat_cols:
            if isinstance(self.le, dict):
                df[col] = self.le[col].transform(df[col])
            else:
                df[col] = self.le.transform(df[col])

        df[self.num_cols] = self.scaler.transform(df[self.num_cols])

        return df

    def predict(self, raw: dict) -> dict:
        """
        Returns:
            {
                "prediction": 0 or 1,
                "label": "Churn" or "No Churn",
                "probability": float   # probability of churn (class 1)
            }
        """
        df = self.preprocess(raw)
        prediction = int(self.model.predict(df)[0])
        proba = float(self.model.predict_proba(df)[0][1])

        return {
            "prediction": prediction,
            "label": "Churn" if prediction == 1 else "No Churn",
            "probability": round(proba * 100, 2),
        }