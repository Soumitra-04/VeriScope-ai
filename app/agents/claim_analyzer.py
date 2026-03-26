import json
import re
from app.tools.llm import generate_response
from app.models.claim import Claim


class ClaimAnalyzer:

    def analyze(self, user_input: str) -> Claim:
        prompt = f"""
Extract structured information from the following claim.

STRICT RULES:
- "intent" must be one of: factual, comparison, opinion
- "type" must be one of: verifiable, subjective
- DO NOT add explanation
- DO NOT add markdown
- RETURN ONLY JSON

Format:
{{
  "claim": "...",
  "entities": ["..."],
  "keywords": ["..."],
  "intent": "...",
  "type": "..."
}}

Claim: "{user_input}"
"""

        response = generate_response(prompt)

        try:
            json_match = re.search(r"\{.*\}", response, re.DOTALL)
            if not json_match:
                raise ValueError("No JSON found in response")

            json_str = json_match.group()

            data = json.loads(json_str)

            data["intent"] = data["intent"].lower()
            data["type"] = data["type"].lower()

            if data["type"] == "factual":
                data["type"] = "verifiable"

            return Claim(**data)

        except Exception as e:
            raise ValueError(f"\nRAW RESPONSE:\n{response}") from e