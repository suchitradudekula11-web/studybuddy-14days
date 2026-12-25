from studybuddy.chains import make_quiz

topic = input("Enter your topic: ").strip()

if not topic:
    topic = "Python Programming"

quiz_set = make_quiz(topic)

score = 0
total = len(quiz_set.questions)

print("\n========== STUDYBUDDY QUIZ ==========")

for number, question in enumerate(quiz_set.questions, start=1):

    print(f"\nQuestion {number}: {question.question}")

    for index, option in enumerate(question.options, start=1):
        print(f"{index}. {option}")

    while True:
        try:
            answer = int(input("Enter your answer (1-4): "))

            if 1 <= answer <= 4:
                break

            print("Please enter a number between 1 and 4.")

        except ValueError:
            print("Please enter a valid number.")

    if answer - 1 == question.correct_index:
        print("Correct answer!")
        score += 1
    else:
        print("Wrong answer!")
        print("Correct answer:",
              question.options[question.correct_index])

print("\n========== QUIZ RESULT ==========")
print("Total Questions:", total)
print("Correct Answers:", score)
print("Wrong Answers:", total - score)
print(f"Final Score: {score}/{total}")

print("\nThank you for using StudyBuddy!")