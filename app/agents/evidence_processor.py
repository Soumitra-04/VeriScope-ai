import json
import re
from typing import List

from app.tools.llm import generate_response
from app.models.claim import Claim
from app.models.evidence import Evidence


class EvidenceProcessor:

    def process(self, claim: Claim, results: list) -> List[Evidence]:

        # Combine snippets into one input
        combined_text = "\n".join(
            [f"{r['title']}: {r['snippet']}" for r in results]
        )

        prompt = f"""
You are an AI that evaluates evidence for a claim.

Claim: "{claim.claim}"

Search Results:
{combined_text}

TASK:
- Extract ONLY clear, complete, and relevant factual statements
- Ignore incomplete, vague, or irrelevant text
- Focus ONLY on statements directly related to the claim
- Extract at MOST 8 high-quality, unique statements

CLASSIFICATION:
- "support" → agrees with the claim
- "contradict" → goes against the claim
IMPORTANT:
- Think carefully about the claim direction
- If a statement implies the opposite (e.g., "C is faster"), it is "contradict"
- Do not misclassify based on wording

STRICT RULES:
- Do NOT include partial sentences
- Do NOT include duplicate ideas
- Do NOT include unrelated topics (e.g., development speed vs execution speed)
- Keep statements concise and meaningful
- Return ONLY JSON
- No markdown
- No explanation

Format:
[
  {{
    "statement": "...",
    "stance": "support | contradict",
    "confidence": 0.0
  }}
]
"""

        response = generate_response(prompt)

        try:

            json_match = re.search(r"\[.*?\]", response, re.DOTALL)

            if not json_match:

                start = response.find("[")
                end = response.rfind("]")

                if start != -1 and end != -1 and end > start:
                    json_str = response[start:end + 1]
                else:
                    raise ValueError("No JSON array found")
            else:
                json_str = json_match.group()

            data = json.loads(json_str)

            unique_statements = set()
            cleaned_evidence = []

            for item in data:
                stmt = item.get("statement", "").strip()

                if len(stmt) < 20:
                    continue

                stmt_lower = stmt.lower()

                if stmt_lower in unique_statements:
                    continue

                unique_statements.add(stmt_lower)

                # Normalize stance
                stance = item.get("stance", "").lower()
                if stance not in ["support", "contradict"]:
                    continue

                # Fix confidence (handle LLM weirdness)
                try:
                    conf = float(item.get("confidence", 0.7))
                except:
                    conf = 0.7

                # Clamp + reduce overconfidence
                conf = max(0.3, min(0.95, conf))

                cleaned_evidence.append(
                    Evidence(
                        statement=stmt,
                        stance=stance,
                        confidence=conf
                    )
                )

            return cleaned_evidence

        except Exception as e:
            raise ValueError(f"\nRAW RESPONSE:\n{response}") from e