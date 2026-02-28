import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def generate_optimization_recommendations(profile: dict):

    prompt = f"""
You are a senior Spark performance engineer.

Given this dataset profile:

{json.dumps(profile, indent=2)}

Analyze and generate:

1. Recommended partition strategy
2. Suggested partition column (if applicable)
3. Shuffle risk assessment
4. Broadcast join recommendations
5. Caching strategy
6. Memory tuning recommendations
7. File format recommendation
8. Estimated performance risks

Return strictly JSON in this format:

{{
  "partition_strategy": "",
  "partition_column": "",
  "shuffle_risks": [],
  "broadcast_recommendations": [],
  "caching_strategy": "",
  "memory_tuning": "",
  "file_format": "",
  "performance_risks": []
}}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are an expert in Spark distributed systems and performance tuning."},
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