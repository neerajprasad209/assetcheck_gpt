import os
import google.generativeai as genai
from dotenv import load_dotenv
from src.logger import get_logger
from src.custom_exception import custom_exception
import sys

load_dotenv()
logger = get_logger(__name__)

class GeminiClient:
    def __init__(self):
        try:
            api_key = os.getenv("GEMINI_API_KEY")
            if not api_key:
                raise custom_exception("GEMINI_API_KEY is missing in .env", sys)
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel("gemini-2.0-flash")
        except Exception as e:
            raise custom_exception(str(e), sys)

    def ask(self, prompt: str) -> str:
        try:
            logger.info("Sending prompt to Gemini...")
            response = self.model.generate_content(prompt)
            return response.text
        except Exception as e:
            raise custom_exception(str(e), sys)
