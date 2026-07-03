import requests
from bs4 import BeautifulSoup
from tavily import TavilyClient
from langchain.tools import tool
from config import TAVILY_API_KEY

# Initialize Tavily
tavily = TavilyClient(api_key=TAVILY_API_KEY)


# -----------------------------
# SEARCH TOOL
# -----------------------------
@tool
def web_search(query: str) -> list:
    """
    Search the web and return structured search results.
    """

    try:
        response = tavily.search(
            query=query,
            max_results=5,
            search_depth="advanced"
        )

        results = []

        for item in response["results"]:

            results.append(
                {
                    "title": item.get("title", ""),
                    "url": item.get("url", ""),
                    "content": item.get("content", "")
                }
            )

        return results

    except Exception as e:

        return [{"error": str(e)}]


# -----------------------------
# SCRAPER
# -----------------------------
@tool
def scrape_url(url: str) -> str:
    """
    Scrape readable article text from URL.
    """

    try:

        headers = {
            "User-Agent":
            "Mozilla/5.0"
        }

        response = requests.get(
            url,
            headers=headers,
            timeout=10
        )

        response.raise_for_status()

        soup = BeautifulSoup(
            response.text,
            "lxml"
        )

        for tag in soup(
            [
                "script",
                "style",
                "header",
                "footer",
                "nav",
                "aside"
            ]
        ):
            tag.decompose()

        text = soup.get_text(
            separator=" ",
            strip=True
        )

        return text[:5000]

    except Exception as e:

        return f"Error scraping {url}\n{e}"
    