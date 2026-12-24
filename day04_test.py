
from studybuddy.chains import explain_chain, study_chain

# STEP 1: Test explain_chain
print("===== EXPLANATION CHAIN =====")

answer = explain_chain.invoke({
    "level": "college",
    "topic": "Python"
})

print(answer)


# STEP 2: Use batch() for three topics
print("\n===== STUDY CHAIN - BATCH PROCESSING =====")

topics = [
    {"level": "college", "topic": "Python"},
    {"level": "college", "topic": "SQL Joins"},
    {"level": "college", "topic": "Machine Learning"}
]

# Process all three inputs using batch()
results = study_chain.batch(topics)

# Display results
for topic, result in zip(topics, results):
    print("\nTopic:", topic["topic"])
    print("Revision Points:")
    print(result)
    print("--------------------------")
