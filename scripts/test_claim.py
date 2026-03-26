from app.agents.claim_analyzer import ClaimAnalyzer
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
if __name__ == "__main__":
    analyzer = ClaimAnalyzer()
    claim = input("Enter a claim: ")
    result = analyzer.analyze(claim)

    print("\nStructured Output:\n")
    print(result.model_dump_json(indent=2))