import yaml

try:
    with open('frigate/config/config.yml', 'r') as f:
        yaml.safe_load(f)
    print("YAML is valid")
except yaml.YAMLError as e:
    print(f"YAML is invalid: {e}")
