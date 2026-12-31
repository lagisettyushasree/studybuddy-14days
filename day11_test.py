
from studybuddy.rag import rag_chain, get_sources

# --------------------------------
# 1. QUESTIONS ANSWERED BY NOTES
# --------------------------------

answerable_questions = [
    "What is Python?",
    "What are Python data types?",
    "What are functions in Python?",
    "What are loops in Python?",
    "What is exception handling?"
]

# --------------------------------
# 2. QUESTIONS NOT ANSWERED BY NOTES
# --------------------------------

unanswerable_questions = [
    "Who invented the telephone?",
    "What is the population of Japan?"
]

# --------------------------------
# 3. TEST ANSWERABLE QUESTIONS
# --------------------------------

print("\n========== ANSWERABLE QUESTIONS ==========")

for question in answerable_questions:

    print("\nQuestion:", question)

    answer = rag_chain.invoke(question)

    print("\nAnswer:")
    print(answer)

    print("\nSources:")

    sources = get_sources(question)

    for source in sources:

        print("File:", source["source"])
        print("Page:", source["page"])
        print("Retrieved content:", source["content"][:150])

# --------------------------------
# 4. TEST UNANSWERABLE QUESTIONS
# --------------------------------

print("\n========== UNANSWERABLE QUESTIONS ==========")

for question in unanswerable_questions:

    print("\nQuestion:", question)

    answer = rag_chain.invoke(question)

    print("\nAnswer:")
    print(answer)