from app.agents.claim_analyzer import ClaimAnalyzer
from app.agents.research_agent import ResearchAgent
from app.agents.evidence_processor import EvidenceProcessor
from app.agents.reasoning_agent import ReasoningAgent
from app.agents.verdict_agent import VerdictAgent


if __name__ == "__main__":
    analyzer = ClaimAnalyzer()
    researcher = ResearchAgent()
    processor = EvidenceProcessor()
    reasoner = ReasoningAgent()
    verdict_agent = VerdictAgent()

    user_input = input("Enter a claim: ")

    claim = analyzer.analyze(user_input)
    results = researcher.research(claim)
    evidence = processor.process(claim, results)

    verdict = reasoner.reason(evidence)

    final_output = verdict_agent.generate(claim, evidence, verdict)

    print("\nFinal Explanation:\n")
    print(final_output)