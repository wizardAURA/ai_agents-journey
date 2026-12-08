import os
from pathlib import Path
from dotenv import load_dotenv
from google import genai
from google.genai import types

from caluclate_total_earning import calculate_total_earnings


load_dotenv(Path(__file__).parent / ".env")
print("Key loaded:", bool(os.getenv("GEMINI_API_KEY")))
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
  print("Error: GEMINI_API_KEY is missing from .env")
  raise SystemExit(1)
client = genai.Client(api_key=api_key)
config = types.GenerateContentConfig(
    tools=[calculate_total_earnings],
    max_output_tokens=65536,
    thinking_config=types.ThinkingConfig(thinking_level="LOW"),
    automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),
)

max_steps = 5
steps = 0
finished = False
prompt = "What is my final take-home pay if my gross earnings are 1500000?"
contents =[
  types.Content(
    role ="user",
    parts = [types.Part.from_text(text=prompt)]
  )
]

while steps < max_steps:
  steps += 1
  try:
    response = client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=contents,
        config=config,
    )
    if response.function_calls:
      if response.candidates and response.candidates[0].content:
        contents.append(response.candidates[0].content)
      for call in response.function_calls:
        args = dict(call.args) if call.args else {}
        print(f"Tool requested: {call.name} with args: {args}")

        if call.name == "calculate_total_earnings":
          result = calculate_total_earnings(**args)
        else:
          result = {"error": f"Unknown tool: {call.name}"}

        print(f"Tool result: {result}")

        tool_response_part = types.Part.from_function_response(
            name=call.name,
            response={"result": result},
        )
        contents.append(
                    types.Content(
                        role="user",
                        parts=[tool_response_part],
                    ))
    else:
      print(response.text)
      finished = True
      break
  except Exception as e:
    print(f"API request failed: {e}")


