
# Day 07 – Mini Project: StudyBuddy Web App with Streamlit

## 1. Introduction

Today, I converted my StudyBuddy AI assistant into an interactive web application using Streamlit.

The application integrates the concepts and functionalities learned from Days 2 to 6.

## 2. Technologies Used

- Python
- Streamlit
- LangChain
- Groq
- Pydantic
- VS Code

## 3. Streamlit

Learned how to create interactive web applications using Python and Streamlit without writing HTML or JavaScript.

Used:
- st.title()
- st.caption()
- st.sidebar
- st.text_input()
- st.button()
- st.chat_input()
- st.chat_message()
- st.session_state()

## 4. Features Implemented

### A. AI Chatbot

- Created a chatbot interface.
- Integrated the Day 6 chat function.
- Maintained conversation history using Streamlit session state.
- Used the StudyBuddy system persona.

### B. Topic Explanation

- Added a topic input field in the sidebar.
- Integrated the existing study_chain.
- Generated topic explanations using the configured LLM.

### C. Flashcard Generation

- Integrated the Day 5 make_flashcards() function.
- Generated structured flashcards for selected topics.
- Displayed questions using Streamlit expanders.
- Displayed answers when users expanded the flashcards.

### D. Clear Chat

- Added a Clear Chat button.
- Reset the conversation history while preserving the StudyBuddy system message.

## 5. Session State

Used st.session_state to maintain conversation history and generated results across Streamlit reruns.

## 6. Application Testing

Tested the following features:

- Chat functionality: [Write your actual result]
- Topic explanation: [Write your actual result]
- Flashcard generation: [Write your actual result]
- Clear Chat: [Write your actual result]

## 7. Challenges Faced

Faced an input-format error while connecting the existing study_chain with Streamlit.

Resolved it by passing the required topic and level as a dictionary to study_chain.invoke().

## 8. Learning Outcome

Learned how to build an interactive AI-powered web application using Streamlit.

Successfully integrated chatbot memory, topic explanations and structured flashcard generation into the StudyBuddy project.

## 9. Project Version

StudyBuddy v0.1

## 10. GitHub Repository

https://github.com/lagisettyushasree/studybuddy-14days
