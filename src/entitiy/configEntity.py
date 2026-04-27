from dataclasses import dataclass
from pathlib import Path
import pandas as pd
@dataclass
class Dataingestionconfig:
    kagle_path:Path

@dataclass
class DataValidationconfig:
    schema_dict:dict
    df:pd.DataFrame

@dataclass
class Datatransformationconfig:
    train_output_path:Path
    test_output_path:Path
    le_pickle_path:Path
    scaler_pickle_path:Path

@dataclass
class Modeltrainerconfig:
    model_output_path:Path

@dataclass
class Modelevaluationconfig:
    report_output_path:Path
