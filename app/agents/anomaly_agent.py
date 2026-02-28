import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_anomaly_analysis(profile: dict):

    prompt = f"""
You are a distributed systems data engineer.

Given the dataset profile:

{json.dumps(profile, indent=2)}

Identify:

1. Potential anomalies
2. Data skew risks
3. Columns likely to cause shuffle performance issues
4. Monitoring metrics that should be tracked

Return strictly JSON:
{{
  "anomalies": [],
  "skew_risks": [],
  "performance_concerns": [],
  "monitoring_recommendations": []
}}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a senior Spark performance engineer."},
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
