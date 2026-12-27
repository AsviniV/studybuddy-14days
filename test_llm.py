
from studybuddy.llm import get_llm

question = "Explain what an LLM is in 3 short lines."

roles = [
    "You are a patient teacher for absolute beginners.",
    "You are a strict examiner. Explain clearly and precisely.",
    "You are a friendly cricket fan. Explain everything using cricket examples."
]

for role in roles:
    print("\nSYSTEM MESSAGE:", role)

    llm = get_llm(temperature=0)

    reply = llm.invoke([
        ("system", role),
        ("human", question)
    ])

    print("AI RESPONSE:", reply.content)
