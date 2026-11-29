import requests
import json

r = requests.get('https://jsonplaceholder.typicode.com/todos')
r.text
r.raise_for_status()
data = r.json()
with open("todos.json","w", encoding="utf-8") as f:
    json.dump(data, f, ensure_ascii=False, indent=2)
