from src.pipeline.data_pipeline import run_data_pipeline
from src.pipeline.model_pipeline import run_model_pipeline
transformation_artifacts=run_data_pipeline()
model_evaluation_artifacts=run_model_pipeline(transformation_artifacts)
print("Model Evaluation Sonuçlari:")
print(f"Confusion Matrix:\n{model_evaluation_artifacts.confusion_matrix}")
print(f"Classification Report:\n{model_evaluation_artifacts.classification_report}")
print(f"Accuracy Score: {model_evaluation_artifacts.accuracy_score}")
