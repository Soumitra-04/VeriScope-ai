from app.tools.search import search_web
from app.models.claim import Claim


class ResearchAgent:

    def research(self, claim: Claim):
        query = claim.claim

        results = search_web(query)

        return results