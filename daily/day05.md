
# Day 5 – Structured Output: Flashcards and Quizzes

## What I learned

1. Free-text LLM responses are difficult for applications to process reliably.
2. Pydantic helps define data structures and validate AI-generated data.
3. with_structured_output() allows an LLM to return data matching a Pydantic model.
4. Field() helps define descriptions and validation constraints.
5. Structured output can be used for flashcards, quizzes and data extraction.

## What I built

### 1. Flashcard Generator

Created a FlashcardSet Pydantic model.

Generated five flashcards for SQL Joins, each containing:
- Question
- Answer

### 2. Quiz Generator

Created QuizQuestion and QuizSet models.

Generated three multiple-choice questions, each containing:
- Question
- Four answer options
- Correct answer index

### 3. Validation

Added validation to ensure:
- Exactly five flashcards.
- Exactly three quiz questions.
- Exactly four unique options per question.
- Correct answer index between 0 and 3.

### 4. Interactive Terminal Quiz

Built a quiz that:
- Displays generated questions.
- Accepts user answers.
- Checks correct and incorrect answers.
- Calculates the final score and percentage.

## Key takeaway

Today I learned how structured output makes LLM responses more predictable and useful for building real-world AI applications.

Pydantic validates the structure of AI-generated data, while application-level checks help verify correctness.
