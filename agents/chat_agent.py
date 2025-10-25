from openai import OpenAI
import os, json
from dotenv import load_dotenv
from agents.memory_manager import load_memory, save_memory

load_dotenv()
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

def chat_with_memory(user_input):
    history = load_memory()

    messages = [{"role": "system", "content":"You are a helpful assistant."}]
    messages += history
    messages.append({"role": "user", "content": user_input})

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=messages
    )
    answer = response.choices[0].message.content

    history.append({"role": "user", "content": user_input})
    history.append({"role": "system", "content": answer})
    save_memory(history)

    return answer