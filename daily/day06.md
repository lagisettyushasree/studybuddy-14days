
# Day 06 – A Chatbot That Remembers

## 1. Understanding LLM Memory

Learned that LLMs are stateless between calls unless conversation history is provided.

## 2. Chat History

Used LangChain message types:
- SystemMessage
- HumanMessage
- AIMessage

Stored previous messages and sent the conversation history to the LLM with each new request.

## 3. StudyBuddy Persona

Created a friendly StudyBuddy system message.

StudyBuddy:
- Explains concepts in simple language.
- Encourages learners.
- Helps with academic subjects.
- Asks a check-your-understanding question after explanations.
- Avoids inventing personal information.

## 4. History Trimming

Implemented a trimming function that keeps:
- The system message.
- The last four conversation messages.

This helps reduce the amount of conversation history sent to the LLM.

## 5. Memory Testing

Tested StudyBuddy by sharing a name and exam date, discussing other topics, and asking it to recall the information.

### Before Trimming

Observation: [Write your actual observation here.]

### After Trimming

Observation: [Write your actual observation here.]

## 6. Interactive Chatbot

Created a terminal-based chatbot that:
- Accepts user messages.
- Sends conversation history to the LLM.
- Displays AI responses.
- Updates conversation history.
- Trims older messages.

## 7. Learning Outcome

Learned how chat history creates short-term conversational memory and how trimming controls the amount of history sent to an LLM.
