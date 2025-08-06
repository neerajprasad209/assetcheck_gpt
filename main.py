import json
import time
from src.inference_agent import extract_product_line
from src.logger import get_logger
from src.custom_exception import custom_exception
from config.path_config import INPUT_PATH, OUTPUT_PATH
import os
from dotenv import load_dotenv

logger = get_logger(__name__)
load_dotenv()

def is_valid_result(result: dict) -> bool:
    """Check that all required fields are present and not empty after stripping."""
    return all(str(result.get(k, "") or "").strip() for k in ["asset_classification", "manufacturer", "product_line"])

def process_batch(input_path: str, output_path: str):
    try:
        logger.info("======================================: Start processing file")
        with open(input_path, "r", encoding="utf-8") as f:
            products = json.load(f)

        results = []
        for i, product in enumerate(products, start=1):
            logger.info(f"Processing item {i}/{len(products)}: {product.get('model_number')}")
            for attempt in range(5):
                try:
                    result = extract_product_line(product)
                    if is_valid_result(result):
                        break
                    logger.warning(f"Incomplete result. Retrying in 60 seconds... [{attempt + 1}/5]")
                    time.sleep(60)
                except Exception as e:
                    logger.warning(f"Error on attempt {attempt + 1}: {e}")
                    time.sleep(60)
            else:
                logger.warning("All retries failed. Adding fallback.")
                result = {
                    "asset_classification": "",
                    "manufacturer": "",
                    "model_number": product.get("model_number", ""),
                    "product_line": "",
                    "source_urls": [],
                    "search_snippets": [],
                    "raw_response": ""
                }
            results.append(result)

        # Ensure output folder exists
        output_dir = os.path.dirname(output_path)
        if output_dir and not os.path.exists(output_dir):
            os.makedirs(output_dir)

        # Load existing output if any
        if os.path.exists(output_path):
            with open(output_path, "r", encoding="utf-8") as f:
                existing_results = json.load(f)
        else:
            existing_results = []

        # Append new results
        combined_results = existing_results + results

        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(combined_results, f, indent=2)

        print(f"\nAppended {len(results)} products. Total: {len(combined_results)}. Saved to: {output_path}")

    except Exception as e:
        logger.error(f"Batch processing failed: {str(e)}")
        print(f"Batch processing failed: {str(e)}")

if __name__ == "__main__":
    input_path = INPUT_PATH
    output_path = OUTPUT_PATH
    process_batch(input_path, output_path)
