import os
from google import genai
from dotenv import load_dotenv
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=api_key)

def generate_response(prompt_text):
    response = client.models.generate_content(
        model = "gemini-2.5-flash",
        contents = prompt_text
    )
    
    return response.text

user_prompt = input("Describe the prompt : ")
response = generate_response(user_prompt)
print(response)
