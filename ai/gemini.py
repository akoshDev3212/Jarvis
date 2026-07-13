import os
from google import genai
from dotenv import load_dotenv

load_dotenv()


class GeminiAI:

    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")

        self.client = genai.Client(api_key=api_key)

    def ask(self, prompt):

        try:

            response = self.client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )

            return response.text

        except Exception as e:

            return f"AI Error: {e}"


ai = GeminiAI()