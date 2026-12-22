
from dotenv import load_dotenv
from langchain_groq import ChatGroq

load_dotenv()

# Connect to Groq
llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0.3
)

# Same question for all three personalities
question = "Explain what an LLM is."

# Three different system messages
roles = [
    "You are a patient teacher for absolute beginners.",
    "You are a strict examiner. Explain using formal and technical language.",
    "You are a friendly teacher who explains everything using cricket examples."
]

# Generate responses
for role in roles:

    print("\n================================")
    print("PERSONALITY:", role)
    print("================================")

    reply = llm.invoke([
        ("system", role),
        ("human", question)
    ])

    print(reply.content)
