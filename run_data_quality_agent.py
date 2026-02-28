from app.agents.data_quality_agent import generate_data_quality_rules
import json

result = generate_data_quality_rules(
    "data/sample_datasets/orders_profile.json"
)

print(json.dumps(result, indent=4))