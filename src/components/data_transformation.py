from src.entitiy.configEntity import Datatransformationconfig
from src.entitiy.artifactsEntity import DataTransformationArtifacts, DataValidationArtifacts, DataIngestionArtifacts
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
import pickle
import pandas as pd


class DataTransformation:
    def __init__(self, config: Datatransformationconfig,
                 data_validation_artifacts: DataValidationArtifacts,
                 df: DataIngestionArtifacts):
        self.config = config
        self.data_validation_artifacts = data_validation_artifacts
        self.df = df

    def split_data(self):
        df = self.df
        x = df.drop(columns=["Exited", "RowNumber", "CustomerId", "Surname"])
        y = df["Exited"]
        x_train, x_test, y_train, y_test = train_test_split(
            x, y, test_size=0.2, random_state=42
        )
        return x_train, x_test, y_train, y_test

    def scale_and_encode(self, x_train, x_test):
        cat_cols = x_train.select_dtypes(include=["object"]).columns.tolist()
        num_cols = x_train.select_dtypes(include=["int64", "float64"]).columns.tolist()

        le_dict = {}
        for col in cat_cols:
            le = LabelEncoder()
            x_train[col] = le.fit_transform(x_train[col])
            x_test[col]  = le.transform(x_test[col])
            le_dict[col] = le          # sözlüğe kaydet

        scaler = StandardScaler()
        x_train[num_cols] = scaler.fit_transform(x_train[num_cols])
        x_test[num_cols]  = scaler.transform(x_test[num_cols])

        le_pickle_path     = self.config.le_pickle_path
        scaler_pickle_path = self.config.scaler_pickle_path

        le_pickle_path.parent.mkdir(parents=True, exist_ok=True)
        scaler_pickle_path.parent.mkdir(parents=True, exist_ok=True)

        with open(le_pickle_path, "wb") as f:
            pickle.dump(le_dict, f)          

        with open(scaler_pickle_path, "wb") as f:
            pickle.dump(scaler, f)

        return x_train, x_test

    def initiate_data_transformation(self):
        if not self.data_validation_artifacts.is_valid:
            raise Exception(
                f"Data validation failed: {self.data_validation_artifacts.message}"
            )

        x_train, x_test, y_train, y_test = self.split_data()
        x_train, x_test = self.scale_and_encode(x_train, x_test)

        train_output_path = self.config.train_output_path
        test_output_path  = self.config.test_output_path
        train_output_path.parent.mkdir(parents=True, exist_ok=True)
        test_output_path.parent.mkdir(parents=True, exist_ok=True)

        train_df = pd.concat([x_train, y_train], axis=1)
        test_df  = pd.concat([x_test,  y_test],  axis=1)
        train_df.to_csv(train_output_path, index=False)
        test_df.to_csv(test_output_path,   index=False)

        data_transformation_artifacts = DataTransformationArtifacts(
            train_output_path=train_output_path,
            test_output_path=test_output_path,
            le_pickle_path=self.config.le_pickle_path,
            scaler_pickle_path=self.config.scaler_pickle_path,
        )
        return data_transformation_artifacts