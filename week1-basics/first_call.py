"""Week 1 (Tue 15 Dec): first Claude API call.

Setup:
  1. Copy .env.example to .env and paste your API key.
  2. pip install -r requirements.txt
  3. python week1-basics/first_call.py
"""
import anthropic
from dotenv import load_dotenv

load_dotenv()
client = anthropic.Anthropic()  # reads ANTHROPIC_API_KEY from .env

message = client.messages.create(
    model="claude-sonnet-5-5",
    max_tokens=500,
    messages=[{"role": "user", "content": "Explain what an API is in 3 sentences."}],
)
print(message.content[0].text)
