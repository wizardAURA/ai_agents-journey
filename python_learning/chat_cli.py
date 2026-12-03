import json
from pathlib import Path 
import os 
from dotenv import load_dotenv
from google import genai

load_dotenv(Path(__file__).parent / ".env")
api_key = os.getenv("GEMINI_API_KEY")
if not api_key:
    print("Error: GEMINI_API_KEY is missing from .env")
    raise SystemExit(1)
HISTORY_FILE = Path(__file__).parent / "chat_history.json"

def load_history(file_path: str) -> list[dict]:
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return []

def save_history(history:list[dict], file_path:str)-> None:
    with open(file_path,"w",encoding="utf-8")as f:
              json.dump(history,f,ensure_ascii=False,indent=2)

history = load_history(HISTORY_FILE)
client = genai.Client(api_key=api_key)
while True:
     user_input = input("You: ").strip()
     if user_input.lower() in {"exit","quit"}:
            print("Exiting the chat.")
            break
     elif not user_input:
            print("Please enter a message.")
            continue
     else:
          history.append({"role":"user","content":user_input})
          try:
              transcript = "\n".join(f"{msg['role'].capitalize()}: {msg['content']}" for msg in history)
              interaction = client.interactions.create(
                  model="gemini-3.5-flash-lite",
                  input=transcript,
                  generation_config={"max_output_tokens": 65536, "thinking_level": "low"},   
              )
              reply = interaction.output_text.strip()
              print(f"AI: {reply}")
              history.append({"role":"assistant","content":reply})
              save_history(history,HISTORY_FILE)
          except Exception as e:
              print(f"API request failed: {e}") 
        