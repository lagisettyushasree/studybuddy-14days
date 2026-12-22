
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Load API key
load_dotenv()

# Connect to Groq model
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3
)

# Send a question to the AI
reply = llm.invoke([
    ("system", "You are a patient teacher for absolute beginners."),
    ("human", "Explain what an LLM is in 3 short lines.")
])

# Display AI response
print(reply.content)