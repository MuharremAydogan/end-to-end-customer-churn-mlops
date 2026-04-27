import kagglehub
from src.entitiy.configEntity import Dataingestionconfig
from src.entitiy.artifactsEntity import DataIngestionArtifacts
import pandas as pd
class DataIngestion:
    def __init__(self,config:Dataingestionconfig):
        self.config = config

    def initiate_data_ingestion(self)->DataIngestionArtifacts:
        path = kagglehub.dataset_download(self.config.kagle_path)
        path=path +"\\"+ "Customer-Churn-Records.csv"
        df=pd.read_csv(path)
        return DataIngestionArtifacts(df=df)

    
            