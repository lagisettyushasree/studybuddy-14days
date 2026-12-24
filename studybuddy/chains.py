
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda

from studybuddy.llm import get_llm

# Get the language model
llm = get_llm()

# Step 1: Create the explanation prompt
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You explain topics to a {level} learner "
        "in simple language and under 120 words."
    ),
    ("human", "Explain {topic}.")
])

# Step 2: Create the explanation chain
explain_chain = (
    explain_prompt
    | llm
    | StrOutputParser()
)

# Step 3: Create the revision points prompt
points_prompt = ChatPromptTemplate.from_template(
    "Turn this explanation into exactly 3 short "
    "revision bullet points:\n\n{text}"
)

# Step 4: Create the complete study workflow
study_chain = (
    explain_chain
    | RunnableLambda(lambda text: {"text": text})
    | points_prompt
    | llm
    | StrOutputParser()
)
