from duckduckgo_search import DDGS
from utils.logger import logger

class Web:
    def search(self, query, max_results=5):
        """Performs a web search."""
        try:
            with DDGS() as ddgs:
                results = list(ddgs.text(query, max_results=max_results))
            return results
        except Exception as e:
            logger.error(f"Web search failed: {e}")
            return []
