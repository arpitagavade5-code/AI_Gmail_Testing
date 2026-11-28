import os
from dotenv import load_dotenv
from google import genai

# Load API key from .env
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env file")

client = genai.Client(api_key=api_key)

response = client.interactions.create(
model="gemini-3.6-flash",
    input="Explain what a software QA tester does in 3 simple sentences."
)

print(response.output_text)