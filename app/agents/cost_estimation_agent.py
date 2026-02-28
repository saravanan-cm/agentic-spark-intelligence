import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_cost_estimation(profile: dict, optimization: dict):

    prompt = f"""
You are a cloud cost optimization engineer.

Given:

Dataset profile:
{json.dumps(profile, indent=2)}

Optimization recommendations:
{json.dumps(optimization, indent=2)}

Estimate:

1. Approximate dataset size in GB (based on row_count and column_count assumptions)
2. Estimated shuffle volume in GB
3. Suggested number of executors
4. Suggested executor memory
5. Estimated cloud cost per run (USD)
6. Cost risk level (low/medium/high)
7. Cost optimization recommendations

Return strictly JSON:

{{
  "estimated_dataset_size_gb": "",
  "estimated_shuffle_gb": "",
  "suggested_executors": "",
  "executor_memory": "",
  "estimated_cost_per_run_usd": "",
  "cost_risk_level": "",
  "cost_optimization_recommendations": []
}}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an expert in Spark infrastructure cost engineering."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.2,
    )

    content = response.choices[0].message.content
    if not content:
        raise ValueError("LLM returned an empty response")

    # Strip markdown code fences if present
    content = content.strip()
    if content.startswith("```"):
        content = content.split("\n", 1)[1] if "\n" in content else content[3:]
    if content.endswith("```"):
        content = content[:-3]
    content = content.strip()

    return json.loads(content)