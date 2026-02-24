import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class GeminiClient:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        if not api_key:
            raise ValueError("GEMINI_API_KEY not found.")

        # Configure API key properly
        genai.configure(api_key=api_key)

        # Create model instance
        self.model = genai.GenerativeModel("gemini-2.5-flash")

    def generate(self, prompt):
        try:
            response = self.model.generate_content(prompt)
            return response.text

        except Exception as e:
            return f"⚠️ Technical Error: {str(e)}"