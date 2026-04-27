from dataclasses import dataclass
from pathlib import Path
import pandas as pd
@dataclass
class DataIngestionArtifacts:
    df:pd.DataFrame

@dataclass
class DataValidationArtifacts:
    is_valid:bool
    message:str

@dataclass
class DataTransformationArtifacts:
    train_output_path:Path
    test_output_path:Path
    le_pickle_path:Path
    scaler_pickle_path:Path    

@dataclass
class ModelTrainerArtifacts:
    model_output_path:Path
    
@dataclass
class ModelEvaluationArtifacts:
    confusion_matrix:str
    classification_report:str
    accuracy_score:float