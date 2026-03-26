from typing import List
from app.models.evidence import Evidence
from app.models.verdict import Verdict


class ReasoningAgent:

    def reason(self, evidence_list: List[Evidence]) -> Verdict:

        # Optional: limit evidence to avoid noise
        evidence_list = evidence_list[:6]

        support_score = 0
        contradict_score = 0

        for e in evidence_list:
            if e.stance == "support":
                # 🔥 weaken support slightly
                support_score += e.confidence * 0.8
            elif e.stance == "contradict":
                # 🔥 strengthen contradictions
                contradict_score += e.confidence * 1.2

        total = support_score + contradict_score

        if total == 0:
            return Verdict(
                verdict="uncertain",
                confidence=0.0,
                support_score=0.0,
                contradict_score=0.0
            )

        final_score = support_score / total

        # 🔥 more decisive thresholds
        if final_score > 0.55:
            verdict = "true"
        elif final_score < 0.45:
            verdict = "false"
        else:
            verdict = "uncertain"

        return Verdict(
            verdict=verdict,
            confidence=round(final_score, 2),
            support_score=round(support_score, 2),
            contradict_score=round(contradict_score, 2)
        )