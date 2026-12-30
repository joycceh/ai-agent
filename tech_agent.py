from dotenv import load_dotenv
from openai import OpenAI

from news import get_news
from datetime import date

import json

load_dotenv()

client = OpenAI() 

# Define a list of callable tools for the model ie. news summariser 
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_news",
            "strict": True,
            "description": (
                "Get the latest tech news stories from the Guardian, with each story's title, link and article text. "
                "Use this when the user asks about current or recent tech news. "
                "Do not use it for general questions, such as explaining what a technology is."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "limit": {
                        "type": "integer",
                        "description": "How many headlines to get, from 1 to 10. Use 5 if the user doesn't say.",
                    },
                },
                "required": ["limit"],
                "additionalProperties": False,
            },
        },
    },
]

# Messages tracks the conversation so far because LLMs dont have memory 
messages = [
    {
        "role": "system",
        "content": (
            f"Today's date is {date.today()}. "
            "You summarise daily tech news for a beginner. "
            "Write 2-3 plain English sentences per story and include the link. "
            "If the user asks for a number of stories, show exactly that many. "
            "Otherwise, show every story the tool returns. "
            "If there aren't enough stories, say so. "
            "Only use facts from your tools. If you can't read an article, say so."
        ),
    },
]

while True: 
  user_input = input("You: ")
  if user_input.strip().lower() in ("exit", "quit"):
    break 

  # Append what user types into convo history
  messages.append({"role": "user", "content": user_input})

  # Keep going until the model has a final answer (max 5 rounds)
  for step in range(5):
    response = client.chat.completions.create(
      model="gpt-6-luna",
      # Role covers --> system (developer setting the rules), user (the person asking), assistant (the LLM reply), tool (results from functions)
      # System rule goes on top of the messages, loaded in and understood by LLM at beginning of convo 
      messages=messages, 
        # {"role": "system", "content": "Speak like a pirate."},
        # {"role": "user", "content": "Explain what an AI agent is in one sentence."},
      # Provide the list for tool schema 
      tools=tools,
      reasoning_effort="none",
    )

    # Save model's response, this includes tool reqs too 
    message = response.choices[0].message
    messages.append(message) 

    # If no tool needed, final answer is reached 
    if not message.tool_calls: 
      print("Bot:", message.content)
      break

    # Run each tool the model asks for and save result 
    for call in message.tool_calls:
      print("Using tool:", call.function.name, call.function.arguments)
      limit = json.loads(call.function.arguments)["limit"]
      # Run tool with user provided limit 
      result = get_news(limit)
      # Add headlines to the conversation for the model to read and summarise
      messages.append({
        "role": "tool",
        "tool_call_id": call.id,
        # Headlines
        "content": result,
      })
  else:
    print("Bot: Sorry, I'm having a bad day today!")