import os
from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

# Initialize Gemini Client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Test Prompt Execution
response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Hello Ultron! Describe your mission in one sentence."
)

print("Response from Gemini:")
print(response.text)
