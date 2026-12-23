
# Day 03 – Open and Closed Models: Groq, Ollama and LangChain

## 1. Understanding Open-Weight and Closed Models

Learned the difference between open-weight and closed AI models.

Open-weight models:
- Llama
- Gemma
- Mistral

Closed models:
- GPT
- Gemini
- Claude

## 2. Understanding Groq and Ollama

Groq:
- Cloud-based model inference.
- Requires an internet connection and API key.
- Provides fast model responses.

Ollama:
- Runs downloaded models locally.
- Supports offline usage after downloading.
- Uses local system resources.

## 3. Ollama Installation

- Installed Ollama on Windows.
- Downloaded the Llama 3.2 model.
- Tested the model using the Ollama terminal.
- Verified the downloaded model using `ollama list`.

## 4. Model Comparison Experiment

Compared three models using the same three prompts.

Models:
1. Groq GPT-OSS 120B
2. Groq GPT-OSS 20B
3. Ollama Llama 3.2

### Model Comparison Results

| Model | Question | Response Time (seconds) | Quality Score (1–5) |
|---|---|---:|---:|
| Groq 120B | Generative AI | [Enter] | [Enter] |
| Groq 20B | Generative AI | [Enter] | [Enter] |
| Ollama | Generative AI | [Enter] | [Enter] |
| Groq 120B | AI Agent | [Enter] | [Enter] |
| Groq 20B | AI Agent | [Enter] | [Enter] |
| Ollama | AI Agent | [Enter] | [Enter] |
| Groq 120B | ML vs DL | [Enter] | [Enter] |
| Groq 20B | ML vs DL | [Enter] | [Enter] |
| Ollama | ML vs DL | [Enter] | [Enter] |

## 5. StudyBuddy Project Implementation

Modified `studybuddy/llm.py` to support two model providers.

- Groq using ChatGroq.
- Ollama using ChatOllama.
- Used LLM_PROVIDER in the .env file.
- Implemented the reusable get_llm() function.

## 6. Learning Outcome

Learned how to compare cloud-based and locally running language models.

Understood how different models vary in response quality and speed.

Successfully modified StudyBuddy to switch between Groq and Ollama using an environment variable.
