import os
from google import genai
from google.genai import types
from dotenv import load_dotenv

class LLM:

    def __init__(self):

        load_dotenv()
        api_key = os.getenv("GEMINI_API_KEY")
        self.client = genai.Client(api_key = api_key)
        grounding_tool = types.Tool(
            google_search = types.GoogleSearch()
        )
        self.config = types.GenerateContentConfig(
            tools = [grounding_tool]
        )

    def generate_response(self, prompt_text):
        response = self.client.models.generate_content(
            model = "gemini-2.5-flash",
            contents = prompt_text,
            config = self.config
        )
        
        return response.text

def main():
    user_prompt = input("Describe the prompt : ")
    llm = LLM()
    response = llm.generate_response(user_prompt)
    print(response)

if(__name__ == "__main__"):
    main()