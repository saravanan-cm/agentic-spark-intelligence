from app.agents.anomaly_agent import generate_anomaly_analysis
import json

result = generate_anomaly_analysis(
    "data/sample_datasets/orders_profile.json"
)

print(json.dumps(result, indent=4))