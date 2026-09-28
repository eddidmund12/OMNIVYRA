from flask import current_app
from google import genai

class GeminiService:
    @staticmethod
    def generate(prompt):
        try:
            client= genai.Client(api_key=current_app.config["GEMINI_API_KEY"])
            response= client.models.generate_content(
                model= current_app.config["GEMINI_MODEL"], contents=prompt
                )
            return True, response.text
        except Exception as e:
            return False, str(e)