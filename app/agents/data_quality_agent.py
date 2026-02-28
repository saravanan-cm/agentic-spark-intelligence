import json
import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def safe_json_parse(content: str):
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        raise ValueError("Model returned invalid JSON:\n" + content)


def generate_data_quality_rules(profile: dict):
    prompt = f"""
You are a senior data engineer.

Given the dataset profile below:

{json.dumps(profile, indent=2)}

Generate:

1. Data quality rules (clear bullet points)
2. Suspicious findings
3. Recommended validation checks
4. Production-ready PySpark validation code
5. Business risk explanation

Return output strictly in JSON format:
{{
    "quality_rules": [],
    "suspicious_findings": [],
    "validation_code": "",
    "business_risks": []
}}
"""

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a senior data platform engineer."},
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
        # Remove opening fence (e.g. ```json)
        content = content.split("\n", 1)[1] if "\n" in content else content[3:]
    if content.endswith("```"):
        content = content[:-3]
    content = content.strip()

    return safe_json_parse(content)