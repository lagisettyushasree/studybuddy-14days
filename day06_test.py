
from langchain_core.messages import (
    SystemMessage,
    HumanMessage
)

from studybuddy.llm import get_llm
from studybuddy.chat import SYSTEM_MESSAGE, chat


# Get the LLM
llm = get_llm()


# PART 1: Test without trimming
print("\n===== TEST 1: WITHOUT TRIMMING =====")

history = [SYSTEM_MESSAGE]

test_messages = [
    "My name is Usha.",
    "My exam date is 15 January 2027.",
    "Tell me an interesting fact about Python.",
    "Explain what SQL is.",
    "What is the difference between AI and ML?",
    "What is my name and exam date?"
]

for user_text in test_messages:
    print("\nYou:", user_text)

    history.append(HumanMessage(content=user_text))

    reply = llm.invoke(history)

    history.append(reply)

    print("StudyBuddy:", reply.content)


# PART 2: Test with trimming
print("\n===== TEST 2: WITH TRIMMING =====")

trimmed_history = [SYSTEM_MESSAGE]

trimmed_messages = [
    "My name is Usha.",
    "My exam date is 15 January 2027.",
    "Tell me an interesting fact about Python.",
    "Explain what SQL is.",
    "What is the difference between AI and ML?",
    "What is my name and exam date?"
]

for user_text in trimmed_messages:
    print("\nYou:", user_text)

    reply, trimmed_history = chat(
        trimmed_history,
        user_text
    )

    print("StudyBuddy:", reply)

    print(
        "Messages currently stored:",
        len(trimmed_history)
    )


print("\n===== DAY 6 MEMORY TEST COMPLETED =====")
