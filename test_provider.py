
from studybuddy.llm import get_llm

# Get the selected model
llm = get_llm()

# Ask a question
response = llm.invoke(
    "Explain AI agents in three simple lines."
)

print("AI Response:")
print(response.content)
