# Day 02 – Set Up and Make Your First LLM Call

## 1. Python Environment Setup

Created a separate Python virtual environment using `venv` to manage project dependencies.

**Commands used:**
- `python -m venv .venv`
- `.venv\Scripts\activate`

Installed the required packages:
- LangChain
- LangChain-Groq
- python-dotenv

## 2. Understanding LangChain and Groq API

**LangChain**

LangChain is a framework that helps connect applications with Large Language Models (LLMs) using a common interface.

**Groq API**

Groq provides access to language models through an API. An API key is used to authenticate Python applications.

**Environment Variables**

Created a `.env` file to securely store the Groq API key.

Example:
`GROQ_API_KEY=your_api_key`

Created `.env.example` to share the required key name without exposing the actual API key.

## 3. First LLM API Call

Connected Python to the Groq LLM using LangChain and successfully generated my first AI response.

**Model Used:** openai/gpt-oss-120b

**Question Asked:** Explain what an LLM is in 3 short lines.

**System Message:** You are a patient teacher for absolute beginners.

**Observation:**

The AI successfully explained what a Large Language Model is in simple language. This confirmed that the Python application was connected to the Groq API successfully.

## 4. System Message Experiment

Tested the same question using three different system messages.

**Personalities Tested:**

1. Patient Teacher – Explained LLM concepts using simple language.
2. Strict Examiner – Provided a formal and technical explanation.
3. Friendly Cricket Teacher – Explained LLM concepts using cricket examples.

**Observation:**

The same question generated different responses depending on the system message. This demonstrated how system instructions influence the AI's response style and explanation.

## 5. Temperature Experiment

Tested the same cricket-based question using two temperature settings.

**Temperature 0:**
- Generated a more predictable and focused response.
- Used structured explanations and examples.

**Temperature 1:**
- Generated more varied and creative responses.
- Used different examples and explanations.

**Observation:**

Temperature influences the variation and creativity of AI-generated responses.

## 6. Project Implementation

Created reusable project files for the StudyBuddy application.

**Files Created:**
- `studybuddy/llm.py` – Created a reusable `get_llm()` function to initialize the chat model.
- `.env.example` – Stored the API key variable name.
- `.gitignore` – Excluded `.env`, `.venv/` and Python cache files.
- `requirements.txt` – Listed the required Python packages.
- `daily/day02.md` – Documented Day 2 learning activities.

## 7. Learning Outcome

Successfully set up a Python development environment and connected an application to a Large Language Model using LangChain and Groq API.

Learned how system messages control AI response behaviour and how temperature settings influence response variation.

This was an important step in developing the StudyBuddy AI-powered learning assistant.
