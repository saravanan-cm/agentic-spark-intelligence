import json
from app.agents.optimization_agent import generate_optimization_recommendations

with open("data/sample_datasets/orders_profile.json", "r") as f:
    profile = json.load(f)

result = generate_optimization_recommendations(profile)

print(json.dumps(result, indent=4))