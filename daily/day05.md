
# Day 05 – Structured Output: Flashcards and Quizzes

## 1. Understanding Structured Output

Learned why structured output is useful for converting AI-generated responses into data that Python applications can process.

## 2. Understanding Pydantic

Used Pydantic BaseModel and Field to define data structures and validation rules.

## 3. Flashcard Models

Created:
- Flashcard
- FlashcardSet

Generated five flashcards about Python Functions.

Each flashcard contains a question and an answer.

## 4. Quiz Models

Created:
- QuizQuestion
- QuizSet

Each quiz question contains:
- One question
- Four answer options
- Correct answer index (0 to 3)

Generated three multiple-choice questions about SQL Joins.

## 5. Structured Output

Used with_structured_output() to generate Pydantic objects directly from the LLM.

## 6. Validation

Checked that:
- Exactly five flashcards were generated.
- Exactly three quiz questions were generated.
- Each question has four options.
- The correct answer index is between 0 and 3.

## 7. Interactive Quiz

Created a terminal-based quiz application.

Implemented:
- Displaying questions and options.
- Accepting user answers.
- Checking correct answers.
- Calculating and displaying the final score.

My quiz score: [Enter your actual score]/3.

## 8. Learning Outcome

Learned how to use Pydantic models and LangChain structured output to generate flashcards and quizzes.

Successfully implemented data validation and an interactive quiz system for my StudyBuddy project.