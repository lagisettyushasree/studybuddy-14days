
from studybuddy.chat import chat, SYSTEM_MESSAGE


# Start a new conversation
history = [SYSTEM_MESSAGE]

print("\n===== STUDYBUDDY CHATBOT =====")
print("Start chatting with StudyBuddy!")
print("Type 'exit' or 'quit' to stop.\n")


while True:

    user_text = input("You: ")

    if user_text.lower().strip() in {"exit", "quit"}:
        print("StudyBuddy: Goodbye! Keep learning!")
        break

    if not user_text.strip():
        print("Please enter a message.")
        continue

    reply, history = chat(history, user_text)

    print("\nStudyBuddy:", reply)

    print(
        "\nMessages in history:",
        len(history)
    )
