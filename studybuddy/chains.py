from studybuddy.schemas import FlashcardSet, QuizSet
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableLambda
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from studybuddy.llm import get_llm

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

# Generate five structured flashcards
def make_flashcards(topic):

    card_maker = get_llm().with_structured_output(
        FlashcardSet
    )

    result = card_maker.invoke(
        f"Create exactly five beginner-friendly flashcards "
        f"about {topic}. Include clear questions and answers."
    )

    return result

# Generate three structured quiz questions
def make_quiz(topic):

    quiz_maker = get_llm().with_structured_output(
        QuizSet
    )

    result = quiz_maker.invoke(
        f"Create exactly three beginner-friendly multiple-choice "
        f"questions about {topic}. Each question must have "
        f"exactly four distinct options and one correct answer. "
        f"Set correct_index to the zero-based index of the "
        f"correct option, from 0 to 3."
    )

    # Validate the generated result
    if len(result.questions) != 3:
        raise ValueError("Exactly three questions are required.")

    for question in result.questions:

        if len(question.options) != 4:
            raise ValueError("Each question must have four options.")

        if not 0 <= question.correct_index <= 3:
            raise ValueError("Invalid correct answer index.")

    return result

# --------------------------------
# DAY 8: DOCUMENT SUMMARISATION
# --------------------------------

summary_prompt = ChatPromptTemplate.from_template(
    """
    Summarise the following study material for a beginner.

    Include:
    1. Main ideas
    2. Important concepts
    3. Key points to remember

    Use clear headings and bullet points.

    Document content:
    {text}
    """
)

summarise_chain = (
    summary_prompt
    | get_llm()
    | StrOutputParser()
)
