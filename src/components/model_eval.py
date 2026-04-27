from src.entitiy.artifactsEntity import (
    ModelTrainerArtifacts,
    ModelEvaluationArtifacts,
    DataTransformationArtifacts
)

from src.entitiy.configEntity import Modelevaluationconfig

import mlflow
import mlflow.sklearn
import pickle
import pandas as pd
import json

from sklearn.metrics import (
    confusion_matrix,
    classification_report,
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


class ModelEvaluation:
    def __init__(
        self,
        config: Modelevaluationconfig,
        modeltrainerartifact: ModelTrainerArtifacts,
        datatransformationartifact: DataTransformationArtifacts
    ):
        self.config = config
        self.modeltrainerartifact = modeltrainerartifact
        self.datatransformationartifact = datatransformationartifact

    def load_model(self):
        path = self.modeltrainerartifact.model_output_path

        with open(path, "rb") as f:
            model = pickle.load(f)

        return model

    def evaluate_model(self):
        
        model = self.load_model()

        
        test_df = pd.read_csv(
            self.datatransformationartifact.test_output_path
        )

        
        X_test = test_df.drop(columns=["Exited"])
        y_test = test_df["Exited"]

        
        y_pred = model.predict(X_test)

        
        conf_matrix = confusion_matrix(y_test, y_pred).tolist()

        class_report = classification_report(
            y_test,
            y_pred,
            output_dict=True
        )

        acc_score = accuracy_score(y_test, y_pred)
        precision = precision_score(y_test, y_pred)
        recall = recall_score(y_test, y_pred)
        f1 = f1_score(y_test, y_pred)
        
        
        mlflow.set_tracking_uri("http://127.0.0.1:8080")
        mlflow.set_experiment("Customer_Churn_Prediction")

        with mlflow.start_run():
            # Log model
            mlflow.sklearn.log_model(model, "model")

            # Log metrics
            mlflow.log_metric("accuracy_score", acc_score)
            mlflow.log_metric("precision_score", precision)
            mlflow.log_metric("recall_score", recall)
            mlflow.log_metric("f1_score", f1)

            # Log artifacts
            mlflow.log_text(
                str(conf_matrix),
                "confusion_matrix.txt"
            )

            mlflow.log_text(
                json.dumps(class_report, indent=4),
                "classification_report.json"
            )
        
        
        evaluation_artifact = ModelEvaluationArtifacts(
            confusion_matrix=str(conf_matrix),
            classification_report=json.dumps(
                class_report,
                indent=4
            ),
            accuracy_score=acc_score
        )

        
        report = {
            "confusion_matrix": conf_matrix,
            "classification_report": class_report,
            "accuracy_score": acc_score,
            "precision_score": precision,
            "recall_score": recall,
            "f1_score": f1
        }

        with open(
            self.config.report_output_path,
            "w",
            encoding="utf-8"
        ) as f:
            json.dump(report, f, indent=4)

        return evaluation_artifact