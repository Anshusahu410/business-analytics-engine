
from google import genai
import os

# 1. Read API key
api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found!")

# 2. Create Gemini client
client = genai.Client(api_key=api_key)

# 3. Send request to Gemini
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Explain gross profit margin in simple business terms."
)

# 4. Display response
print("\nGEMINI RESPONSE:")
print(response.text)
