import os
import requests
from dotenv import load_dotenv
from src.logger import get_logger
from src.custom_exception import custom_exception
import sys
import re

load_dotenv()
logger = get_logger(__name__)

TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
TAVILY_SEARCH_URL = "https://api.tavily.com/search"

def search_model_number(query: str) -> list:
    try:
        query = query.strip()
        # # ✅ Remove slashes, parentheses, collapse spaces
        # query = re.sub(r"[/\\()]", " ", query)           # remove /, \, ( and )
        # query = re.sub(r"\s+", " ", query).strip()       # collapse multiple spaces

        if not query:
            raise custom_exception("Tavily Search Failed: Empty search query provided.", sys)

        logger.info(f" Searching for Query: {query}")
        headers = {"Content-Type": "application/json"}
        body = {
            "api_key": TAVILY_API_KEY,
            "query": query,
            "search_depth": "basic", # "basic" or "advanced"
            "include_answer": False,
            "include_raw_content": False,
            "num_results": 5
        }

        response = requests.post(TAVILY_SEARCH_URL, json=body, headers=headers)
        response.raise_for_status()

        results = response.json().get("results", [])
        data = [
            {
                "content": item.get("content", ""),
                "url": item.get("url", "")
            }
            for item in results if item.get("content")
        ]

        logger.info(f"Found {len(data)} snippets from web search")
        return data

    except Exception as e:
        raise custom_exception(f"Tavily Search Failed: {str(e)}", sys)

