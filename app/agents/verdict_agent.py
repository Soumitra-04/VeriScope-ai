from app.models.claim import Claim
from app.models.evidence import Evidence
from app.models.verdict import Verdict
from app.tools.llm import generate_response


class VerdictAgent:

    def generate(self, claim: Claim, evidence: list[Evidence], verdict: Verdict) -> str:

        evidence_text = "\n".join(
            [f"- {e.statement} ({e.stance})" for e in evidence[:5]]
        )

        prompt = f"""
You are an AI that explains fact-checking results.

STRICT RULE:
- The verdict is ALREADY DECIDED → DO NOT change it
- You must follow it exactly

Claim: "{claim.claim}"

Final Verdict: {verdict.verdict}
Confidence: {verdict.confidence}

Evidence:
{evidence_text}

TASK:
- Explain WHY this verdict is correct
- Do NOT contradict the verdict
- Keep it concise (3-5 lines)

Output format:

Verdict: {verdict.verdict.upper()}
Confidence: {int(verdict.confidence * 100)}%

Explanation:
...
"""

        response = generate_response(prompt)

        return response