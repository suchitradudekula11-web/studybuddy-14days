
from studybuddy.chains import explain_chain, study_chain

# Test 1: Explain a topic
print("\n===== EXPLANATION =====")

explanation = explain_chain.invoke({
    "level": "college",
    "topic": "Machine Learning"
})

print(explanation)


# Test 2: Generate revision points
print("\n===== REVISION POINTS =====")

revision = study_chain.invoke({
    "level": "college",
    "topic": "Machine Learning"
})

print(revision)
