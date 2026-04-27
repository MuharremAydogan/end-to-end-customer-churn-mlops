from src.entitiy.configEntity import DataValidationconfig
from src.entitiy.artifactsEntity import DataValidationArtifacts,DataIngestionArtifacts

class DataValidation:
    def __init__(self, data_validation_config:DataValidationconfig, data_ingestion_artifacts:DataIngestionArtifacts):
        self.data_validation_config = data_validation_config
        self.data_ingestion_artifacts = data_ingestion_artifacts

    def validate_data(self) -> DataValidationArtifacts:
        df = self.data_ingestion_artifacts.df
        schema_dict = self.data_validation_config.schema_dict

        expected_columns = set(schema_dict["columns"])
        actual_columns = set(df.columns)

        missing_columns = expected_columns - actual_columns
        extra_columns = actual_columns - expected_columns

        if missing_columns:
            return DataValidationArtifacts(
                is_valid=False,
                message=f"Missing columns: {missing_columns}"
            )

        if extra_columns:
            return DataValidationArtifacts(
                is_valid=False,
                message=f"Unexpected columns: {extra_columns}"
            )

        return DataValidationArtifacts(
            is_valid=True,
            message="Data is valid"
        )