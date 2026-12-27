
# Day 4 – Prompt Templates and My First Chain

## What I learned

1. Prompt Templates allow us to create reusable prompts using variables such as {topic} and {level}.
2. LCEL (LangChain Expression Language) connects components using the pipe operator (|).
3. StrOutputParser converts the AI response into plain text.
4. .invoke() runs a chain with one input.
5. .batch() runs a chain with multiple inputs.

## What I built

### 1. Explain Chain

Built an explain_chain that explains technical topics based on the learner's level.

### 2. Study Chain

Built a study_chain that takes an explanation and converts it into three revision points.

### 3. Batch Processing

Tested the chain with three Data Engineering topics:

- SQL Joins
- PySpark
- Databricks

## Workflow vs Agent

A workflow follows predefined steps designed by the developer, whereas an agent can decide which actions or tools to use based on the task.

## Key takeaway

Today I learned how to connect multiple LLM operations into a reusable workflow using LangChain LCEL.
