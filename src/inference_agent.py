from src.web_search import search_model_number
from src.gemini_handler import GeminiClient
from src.logger import get_logger
from src.custom_exception import custom_exception
import json
import re
import sys
import time

FALLBACK_OUTPUT = {
    "asset_classification": "",
    "manufacturer": "",
    "model_number": "",  # will be filled dynamically
    "product_line": ""
}


logger = get_logger(__name__)

def clean_json_response(text: str) -> str:
    text = re.sub(r"```(json)?", "", text, flags=re.IGNORECASE).strip()
    match = re.search(r"{.*}", text, re.DOTALL)
    if match:
        return match.group(0)
    return text

def load_prompt_template(path: str) -> str:
    with open(path, "r", encoding="utf-8") as file:
        return file.read()


import time

FALLBACK_OUTPUT = {
    "asset_classification": "Generator Emissions/UREA/DPF Systems",
    "manufacturer": "",
    "model_number": "",  # will be filled dynamically
    "product_line": ""
}

def extract_product_line(data: dict) -> dict:
    try:
        model_number = data.get("model_number", "").strip()
        asset_classification = data.get("asset_classification_name", "").strip()

        if not model_number or not asset_classification:
            raise custom_exception("Both 'model_number' and 'asset_classification_name' are required.", sys)
        

        prompt_template = load_prompt_template("src/prompts/extract_from_web.txt")
        client = GeminiClient()


        search_query = f"{model_number} {asset_classification}"
        search_results = search_model_number(search_query)
        
        snippets = [item["content"] for item in search_results]
        urls = [item["url"] for item in search_results if item.get("url")]

        combined_snippets = "\n".join(snippets[:5])

        prompt = (
            prompt_template
            .replace("{{model_number}}", model_number)
            .replace("{{asset_classification}}", asset_classification)
            .replace("{{search_snippets}}", combined_snippets)
        )

        # Step 3: Call Gemini
        raw_response = client.ask(prompt)
        logger.info("Gemini raw response:\n" + raw_response)


        cleaned = clean_json_response(raw_response)
        parsed = json.loads(cleaned)

        result = {
            "asset_classification": str(parsed.get("asset_classification", "") or "").strip(),
            "manufacturer": str(parsed.get("manufacturer", "") or "").strip(),
            "model_number": str(parsed.get("model_number", model_number) or model_number).strip(),
            "product_line": str(parsed.get("product_line", "") or "").strip(),
            "source_urls": urls,
            "search_snippets": snippets,
            "raw_response": raw_response.strip()
        }


        return result

    except Exception as e:
        raise custom_exception(str(e), sys)
