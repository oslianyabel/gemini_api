from google import genai
from google.genai import types

from config import config

client = genai.Client(api_key=config.GEMINI_API_KEY)


response = client.models.generate_content(
    model="gemini-3-flash-preview",
    contents="Provide a list of 3 famous physicists and their key contributions",
    config=types.GenerateContentConfig(
        thinking_config=types.ThinkingConfig(thinking_level="minimal")
    ),
)

print(response.text)
