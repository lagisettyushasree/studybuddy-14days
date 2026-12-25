
from studybuddy.chains import make_flashcards, make_quiz

# PART 1: Generate flashcards

print("\n===== FLASHCARD GENERATION =====")

flashcard_result = make_flashcards("Python Functions")

print("Topic:", flashcard_result.topic)

for number, card in enumerate(flashcard_result.cards, start=1):

    print(f"\nFlashcard {number}")
    print("Question:", card.question)
    print("Answer:", card.answer)

# PART 2: Generate quiz questions

print("\n===== QUIZ GENERATION =====")

quiz_result = make_quiz("SQL Joins")

print("Topic:", quiz_result.topic)

# Check quiz structure
assert len(quiz_result.questions) == 3

for question in quiz_result.questions:

    assert len(question.options) == 4

    assert 0 <= question.correct_index <= 3

# PART 3: Run interactive quiz

score = 0

print("\n===== START YOUR QUIZ =====")

for number, question in enumerate(
    quiz_result.questions, start=1
):

    print(f"\nQuestion {number}: {question.question}")

    for index, option in enumerate(question.options, start=1):

        print(f"{index}. {option}")

    while True:

        try:
            choice = int(input("Enter your answer (1-4): "))

            if 1 <= choice <= 4:
                break

            print("Please enter a number between 1 and 4.")

        except ValueError:
            print("Please enter a valid number.")

    # Convert user's answer to zero-based index
    user_index = choice - 1

    if user_index == question.correct_index:

        print("Correct answer!")
        score += 1

    else:

        print("Wrong answer!")

        correct_answer = question.options[
            question.correct_index
        ]

        print("Correct answer:", correct_answer)

# PART 4: Display final score

print("\n===== QUIZ RESULT =====")

print("Your score:", score, "/ 3")

if score == 3:
    print("Excellent! All answers are correct.")

elif score >= 2:
    print("Good job! Keep practising.")

else:
    print("Keep learning and try again.")