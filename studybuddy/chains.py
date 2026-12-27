
from studybuddy.schemas import FlashcardSet, QuizSet
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


from studybuddy.llm import get_llm


# Initialize the LLM
llm = get_llm()


# CHAIN 1: Explain a topic
explain_prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        "You explain technical topics to a {level} learner. "
        "Keep your explanation under 120 words. "
        "Use simple examples wherever possible."
    ),
    ("human", "Explain {topic}.")
])

explain_chain = explain_prompt | llm | StrOutputParser()


# CHAIN 2: Convert explanation into revision points
revision_prompt = ChatPromptTemplate.from_template(
    "Convert the following explanation into exactly "
    "3 short and useful revision bullet points:\n\n{text}"
)

study_chain = (
    explain_chain
    | (lambda text: {"text": text})
    | revision_prompt
    | llm
    | StrOutputParser()
)


def make_flashcards(topic):
    card_maker = get_llm().with_structured_output(
        FlashcardSet
    )

    prompt = f"""
    Create exactly 5 beginner-friendly flashcards
    about {topic}.

    Each flashcard must have:
    - A short question
    - A clear one-line answer

    Make the questions useful for revision.
    """

    result = card_maker.invoke(prompt)

    return result


def make_quiz(topic):
    quiz_maker = get_llm().with_structured_output(
        QuizSet
    )

    prompt = f"""
    Create exactly 3 beginner-friendly multiple-choice
    questions about {topic}.

    Each question must have:
    - One question
    - Exactly 4 unique options
    - One correct answer
    - correct_index representing the correct option
      using zero-based indexing (0, 1, 2, or 3).

    Make sure the correct answer is factually accurate.
    """

    result = quiz_maker.invoke(prompt)

    return result
