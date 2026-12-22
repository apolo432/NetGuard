import yaml

def load_targets(path):
    with open(path, encoding="utf-8") as f:
        data = yaml.safe_load(f)
    return data["targets"]
