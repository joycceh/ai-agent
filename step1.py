# Calling openai API 

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI() 

response = client.chat.completions.create(
  model="gpt-6-luna",
  # Messages tracks the conversation so far because LLMS dont have memory 
  # Role covers --> system (developer setting the rules), user (the person asking), assistant (the LLM replY), tool (results from functions)
  # System rule goes on top of the messages, loaded in and understood by LLM at beginning of convo 
  messages=[
    # {"role": "system", "content": "Speak like a pirate."},
    {"role": "user", "content": "Explain what an AI agent is in one sentence."},
  ]
)

print(response.choices[0].message.content)