from src.entitiy.configEntity import Modeltrainerconfig
from src.entitiy.artifactsEntity import DataTransformationArtifacts
from sklearn.ensemble import GradientBoostingClassifier
import pandas as pd
import pickle
from pathlib import Path
class ModelTrainer:
    def __init__(self,config:Modeltrainerconfig,datatransformationartifact:DataTransformationArtifacts):
        self.config=config
        self.datatransformationartifact=datatransformationartifact

    def train_model(self):
        train_df=pd.read_csv(self.datatransformationartifact.train_output_path)
        

        X_train=train_df.drop(columns=['Exited'])
        y_train=train_df['Exited']

        

        model=GradientBoostingClassifier()
        model.fit(X_train,y_train)
        path=Path(self.config.model_output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with open(self.config.model_output_path, 'wb') as f:
            pickle.dump(model, f)

        return model