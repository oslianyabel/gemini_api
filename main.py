from google import genai

from config import config
from models import Model

client = genai.Client(api_key=config.GEMINI_API_KEY)

response = client.models.generate_content(
    model=Model.GEMINI_3_FLASH, contents="Explain how AI works in a few words"
)
print(response.text)
