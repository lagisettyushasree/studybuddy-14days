
from pydantic import BaseModel, Field

# One flashcard
class Flashcard(BaseModel):

    question: str = Field(
        description="A short study question"
    )

    answer: str = Field(
        description="A clear one-line answer"
    )

# Collection of five flashcards
class FlashcardSet(BaseModel):

    topic: str = Field(
        description="The topic of the flashcards"
    )

    cards: list[Flashcard] = Field(
        description="Exactly five flashcards",
        min_length=5,
        max_length=5
    )

# One multiple-choice question
class QuizQuestion(BaseModel):

    question: str = Field(
        description="A multiple-choice question"
    )

    options: list[str] = Field(
        description="Exactly four answer options",
        min_length=4,
        max_length=4
    )

    correct_index: int = Field(
        description="Zero-based index of the correct option, from 0 to 3",
        ge=0,
        le=3
    )

# Collection of three quiz questions
class QuizSet(BaseModel):

    topic: str = Field(
        description="The quiz topic"
    )

    questions: list[QuizQuestion] = Field(
        description="Exactly three quiz questions",
        min_length=3,
        max_length=3
    )