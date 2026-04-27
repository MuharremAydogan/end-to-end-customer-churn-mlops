import yaml

def read_yaml(file_path:str)->dict:
    with open(file_path,"r") as yaml_file:
        config=yaml.safe_load(yaml_file)
    return config