from agents.chat_agent import chat_with_memory

print("🧠 Mini Memory Agent (종료하려면 'exit')")
while True:
    user_input = input("You: ")
    if user_input.lower() == "exit":
        print("👋 Bye!")
        break
    answer = chat_with_memory(user_input)
    print("AI:", answer)