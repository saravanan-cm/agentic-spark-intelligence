import json


def save_profile_to_json(profile: dict, output_path: str):
    with open(output_path, "w") as f:
        json.dump(profile, f, indent=4)