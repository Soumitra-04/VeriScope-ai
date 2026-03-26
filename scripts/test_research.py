from app.agents.claim_analyzer import ClaimAnalyzer
from app.agents.research_agent import ResearchAgent


if __name__ == "__main__":
    analyzer = ClaimAnalyzer()
    researcher = ResearchAgent()

    user_input = input("Enter a claim: ")

    structured_claim = analyzer.analyze(user_input)

    results = researcher.research(structured_claim)

    print("\nTop 7 Search Results:\n")

    for i, r in enumerate(results, 1):
        print(f"{i}. {r['title']}")
        print(f"   {r['link']}")
        print(f"   {r['snippet']}\n")