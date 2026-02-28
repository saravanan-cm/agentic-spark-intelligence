import json
from app.orchestrator.langgraph_flow import build_graph

with open("data/sample_datasets/orders_profile.json", "r") as f:
    profile = json.load(f)

graph = build_graph()

result = graph.invoke({"profile": profile})

print(json.dumps(result["final_report"], indent=4))