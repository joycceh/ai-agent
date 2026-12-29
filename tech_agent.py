# Calling openai API 

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI() 

# Messages tracks the conversation so far because LLMS dont have memory 
messages = []

while True: 
  user_input = input("You: ")
  if user_input.strip().lower() in ("exit", "quit"):
    break 

  # Append what user types into convo history
  messages.append({"role": "user", "content": user_input})

  response = client.chat.completions.create(
    model="gpt-6-luna",
    # Role covers --> system (developer setting the rules), user (the person asking), assistant (the LLM reply), tool (results from functions)
    # System rule goes on top of the messages, loaded in and understood by LLM at beginning of convo 
    messages=messages, 
      # {"role": "system", "content": "Speak like a pirate."},
      # {"role": "user", "content": "Explain what an AI agent is in one sentence."},
  )

  # Return model response 
  reply = response.choices[0].message.content 

  # Append what model returns into convo history
  messages.append({"role": "assistant", "content": reply})
  print("Bot:", reply)