
from studybuddy.chains import study_chain

# Multiple topics
topics = [
    {
        "level": "college",
        "topic": "Python"
    },
    {
        "level": "college",
        "topic": "Machine Learning"
    },
    {
        "level": "college",
        "topic": "Data Science"
    }
]

# Process all topics using batch
results = study_chain.batch(topics)

# Display results
for topic, result in zip(topics, results):

    print("\nTOPIC:", topic["topic"])

    print("REVISION POINTS:")

    print(result)

    print("-------------------------")
