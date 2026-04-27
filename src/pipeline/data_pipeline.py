from src.components.data_ingestion import DataIngestion
from src.components.data_validation import DataValidation
from src.components.data_transformation import DataTransformation
from src.entitiy.configEntity import Dataingestionconfig,DataValidationconfig,Datatransformationconfig
from src.utils.read_yml import read_yaml
from src.entitiy.artifactsEntity import DataIngestionArtifacts,DataValidationArtifacts,DataTransformationArtifacts
from pathlib import Path
import json
def run_data_pipeline():
    config=read_yaml("src/config/config.yml")
    schema=read_yaml("src/config/schema.yml")
    print("veriler okunmaya baslandi...")
    data_ingestion_conf=Dataingestionconfig(config["data_ingestion"]["data_path"])
    
    data_ingestion=DataIngestion(config=data_ingestion_conf)
    data_ingestion_artf=data_ingestion.initiate_data_ingestion()
    print("veriler dogrulanmaya baslandi...")
    data_validation_conf=DataValidationconfig(schema_dict=schema,df=data_ingestion_artf.df)
    data_validation=DataValidation(data_validation_config=data_validation_conf,data_ingestion_artifacts=data_ingestion_artf)
    data_validation_artf=data_validation.validate_data()
    report={
        "is_valid":data_validation_artf.is_valid,
        "validation_details": data_validation_artf.message
    }
    report_path=Path(config["data_validation"]["report_path"])
    report_path.parent.mkdir(parents=True, exist_ok=True)
    with open(report_path, "w") as f:
        json.dump(report, f, indent=4)

    print("veriler islenmeye baslandi...")
    data_transormation_conf=Datatransformationconfig(train_output_path=Path(config["data_transformation"]["train_output_path"]),test_output_path=Path(config["data_transformation"]["test_output_path"]),le_pickle_path=Path(config["data_transformation"]["le_pickle_path"]),scaler_pickle_path=Path(config["data_transformation"]["scaler_pickle_path"]))    
    data_transformer = DataTransformation(
    config=data_transormation_conf,
    data_validation_artifacts=data_validation_artf,
    df=data_ingestion_artf.df
)
    data_transformation_artf=data_transformer.initiate_data_transformation()
    print("data pipeline basariyla tamamlandi...")
    return data_transformation_artf