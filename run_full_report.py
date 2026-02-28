from app.orchestrator.report_generator import generate_full_report
import json

result = generate_full_report(
    "data/sample_datasets/orders_profile.json"
)

print(json.dumps(result, indent=4))