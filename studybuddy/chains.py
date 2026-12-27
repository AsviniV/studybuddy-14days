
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
    