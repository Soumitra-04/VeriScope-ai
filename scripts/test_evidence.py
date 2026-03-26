from app.agents.claim_analyzer import ClaimAnalyzer
from app.agents.research_agent import ResearchAgent
from app.agents.evidence_processor import EvidenceProcessor


if __name__ == "__main__":
    analyzer = ClaimAnalyzer()
    researcher = ResearchAgent()
    processor = EvidenceProcessor()

    user_input = input("Enter a claim: ")

    claim = analyzer.analyze(user_input)
    results = researcher.research(claim)

    evidence = processor.process(claim, results)

    print("\nProcessed Evidence:\n")

    for e in evidence:
        print(f"- {e.statement}")
        print(f"  stance: {e.stance}")
        print(f"  confidence: {e.confidence}\n")