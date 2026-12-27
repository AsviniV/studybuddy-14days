
from pydantic import ValidationError
from studybuddy.schemas import QuizQuestion

try:
    question = QuizQuestion(
        question="What is an INNER JOIN?",
        options=[
            "Matching records",
            "All records",
            "Delete records",
            "Update records"
        ],
        correct_index=5
    )

except ValidationError as error:
    print("Validation failed!")
    print(error)
