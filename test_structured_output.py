
from studybuddy.chains import make_quiz

# Generate quiz
result = make_quiz("SQL Joins")

score = 0
total = len(result.questions)

print("\n================================")
print("       STUDYBUDDY QUIZ")
print("================================")

print("Topic:", result.topic)

for i, question in enumerate(result.questions, start=1):

    print(f"\nQuestion {i}: {question.question}")

    for index, option in enumerate(question.options):
        print(f"{index}. {option}")

    # Validate correct answer index
    assert 0 <= question.correct_index <= 3
    assert len(question.options) == 4

    # Get user answer
    while True:
        try:
            answer = int(input("\nEnter your answer (0-3): "))

            if 0 <= answer <= 3:
                break

            print("Please enter a number between 0 and 3.")

        except ValueError:
            print("Invalid input. Please enter a number.")

    # Check answer
    if answer == question.correct_index:
        print("Correct answer!")
        score += 1
    else:
        print("Incorrect!")
        print(
            "Correct answer:",
            question.options[question.correct_index]
        )

# Final score
print("\n================================")
print("          QUIZ RESULT")
print("================================")

print(f"Your score: {score}/{total}")

percentage = (score / total) * 100
print(f"Percentage: {percentage:.2f}%")
