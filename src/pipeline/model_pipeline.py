from src.components.model import ModelTrainer
from src.components.model_eval import ModelEvaluation
from src.entitiy.artifactsEntity import DataIngestionArtifacts, DataValidationArtifacts, DataTransformationArtifacts, ModelTrainerArtifacts, ModelEvaluationArtifacts
from src.entitiy.configEntity import Modelevaluationconfig,Modeltrainerconfig
from src.utils.read_yml import read_yaml
from pathlib import Path
import json
def run_model_pipeline(data_transformation_artfact:DataTransformationArtifacts):
    config=read_yaml('src/config/config.yml')
    model_trainer_config=Modeltrainerconfig(model_output_path=config['model_trainer']['model_output_path'])
    model_trainer=ModelTrainer(config=model_trainer_config,datatransformationartifact=data_transformation_artfact)
    print("model egitilmeye baslandi...")
    model=model_trainer.train_model()
    model_trainer_artifact=ModelTrainerArtifacts(model_output_path=model_trainer_config.model_output_path)

    model_evaluation_config=Modelevaluationconfig(
        report_output_path=config['model_evaluation']['report_output_path']
    )
    print("model degerlendirmeye baslandi...")
    Path(model_evaluation_config.report_output_path).parent.mkdir(parents=True, exist_ok=True)
    model_evaluation=ModelEvaluation(config=model_evaluation_config,modeltrainerartifact=model_trainer_artifact,datatransformationartifact=data_transformation_artfact)
    model_evaluation_artifact=model_evaluation.evaluate_model()
    print("model degerlendirme tamamlandi...")
    return model_evaluation_artifact