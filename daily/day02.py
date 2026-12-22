
from studybuddy.llm import get_llm

question = "Explain what an LLM is in 3 short lines."

# 1. Patient Teacher
llm = get_llm(temperature=0.3)

reply = llm.invoke([
    ("system", "You are a patient teacher for beginners."),
    ("human", question)
])

print("\n--- PATIENT TEACHER ---")
print(reply.content)


# 2. Strict Examiner
llm = get_llm(temperature=0.3)

reply = llm.invoke([
    ("system", "You are a strict examiner. Explain formally and clearly."),
    ("human", question)
])

print("\n--- STRICT EXAMINER ---")
print(reply.content)


# 3. Cricket Friend
llm = get_llm(temperature=0.3)

reply = llm.invoke([
    ("system", "You are a friendly person. Explain everything using cricket examples."),
    ("human", question)
])

print("\n--- CRICKET FRIEND ---")
print(reply.content)


# 4. Temperature 0
llm = get_llm(temperature=0)

reply = llm.invoke([
    ("system", "You are a patient teacher."),
    ("human", question)
])

print("\n--- TEMPERATURE 0 ---")
print(reply.content)


# 5. Temperature 1
llm = get_llm(temperature=1)

reply = llm.invoke([
    ("system", "You are a patient teacher."),
    ("human", question)
])

print("\n--- TEMPERATURE 1 ---")
print(reply.content)
