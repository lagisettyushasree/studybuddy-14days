
# Day 04 – Prompt Templates and First Chain

## 1. What are Prompt Templates?

Prompt templates are reusable prompts containing placeholders such as {topic} and {level}. We provide values dynamically instead of writing a new prompt every time.

## 2. What is LCEL?

LangChain Expression Language (LCEL) connects multiple components using the pipe symbol (|).

Example:
prompt | llm | parser

## 3. Output Parser

StrOutputParser converts the AI message into plain text, making the response easier to use in Python.

## 4. Workflow vs Agent

A workflow follows predefined steps designed by the developer, whereas an agent decides which steps or tools to use based on the task.

## 5. Practical Implementation

Created explain_chain to explain topics according to the learner's level.

Created study_chain to convert explanations into three short revision points.

Tested the workflow using:
- Python
- SQL Joins
- Machine Learning

Used .batch() to process multiple topics.

## 6. Learning Outcome

Learned how to create reusable prompt templates, connect LLMs using LCEL, convert responses into plain text, and build a two-step AI workflow using LangChain.

This workflow is an important foundation for my StudyBuddy AI learning assistant.
