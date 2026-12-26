
from langchain_core.messages import (
    SystemMessage,
    HumanMessage,
    AIMessage
)

from studybuddy.llm import get_llm


# StudyBuddy personality
SYSTEM_MESSAGE = SystemMessage(
    content="""
    You are StudyBuddy, a friendly study assistant for beginners.

    Your responsibilities:
    1. Explain difficult topics in simple language.
    2. Encourage learners and motivate them.
    3. Give clear and accurate answers.
    4. Help students with Python, SQL, Data Science,
       Machine Learning and other academic subjects.
    5. Do not invent personal information about the learner.
    6. If you do not know something, say so honestly.
    7. At the end of explanations, ask one
       check-your-understanding question.
    """
)


# Keep the system message and the last four messages
def trim_history(history):
    system_message = history[0]
    recent_messages = history[1:]

    return [system_message] + recent_messages[-4:]


# Chat function
def chat(history, user_text):

    # Add the user's new message
    updated_history = history + [HumanMessage(content=user_text)]

    # Trim old messages before sending to the LLM
    updated_history = trim_history(updated_history)

    # Get the LLM
    llm = get_llm()

    # Send conversation history to the LLM
    reply = llm.invoke(updated_history)

    # Add AI response to history
    updated_history.append(reply)

    # Trim history again
    updated_history = trim_history(updated_history)

    # Return reply and updated history
    return reply.content, updated_history
