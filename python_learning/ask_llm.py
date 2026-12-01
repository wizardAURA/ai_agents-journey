import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai

load_dotenv(Path(__file__).parent / ".env")
print("Key loaded:", bool(os.getenv("GEMINI_API_KEY")))
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
  print("Error: GEMINI_API_KEY is missing from .env")
  raise SystemExit(1)

client = genai.Client(api_key=api_key)

generation_config = {
    'max_output_tokens': 65536,
    'thinking_level': 'low',
}
prompt = "Explain why decorators are useful in Python in 2 clear sentences."


try:
  interaction = client.interactions.create(
      model="gemini-3.5-flash-lite",
      input=prompt,
      generation_config=generation_config,
  )
  print(interaction.output_text)
except Exception as e:
  print(f"API request failed: {e}")


