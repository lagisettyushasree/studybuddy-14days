
import streamlit as st

from langchain_core.messages import HumanMessage, AIMessage

from studybuddy.chat import chat, SYSTEM_MESSAGE
from studybuddy.chains import (
    study_chain,
    make_flashcards,
    summarise_chain
)
from studybuddy.loaders import load_all


# --------------------------------
# 1. PAGE CONFIGURATION
# --------------------------------

st.set_page_config(
    page_title="StudyBuddy",
    page_icon="📚",
    layout="wide"
)


# --------------------------------
# 2. APP TITLE
# --------------------------------

st.title("📚 StudyBuddy")
st.caption("Your AI-powered personal study assistant")


# --------------------------------
# 3. SESSION STATE
# --------------------------------

if "notes_summary" not in st.session_state:
    st.session_state.notes_summary = None

if "history" not in st.session_state:
    st.session_state.history = [SYSTEM_MESSAGE]

if "explanation" not in st.session_state:
    st.session_state.explanation = None

if "flashcards" not in st.session_state:
    st.session_state.flashcards = None

if "flashcard_topic" not in st.session_state:
    st.session_state.flashcard_topic = ""


# --------------------------------
# 4. SIDEBAR
# --------------------------------

st.sidebar.title("📖 Study Tools")

topic = st.sidebar.text_input(
    "Enter your topic",
    placeholder="Example: Python Functions"
)


# --------------------------------
# 5. SUMMARISE MY NOTES BUTTON
# --------------------------------

if st.sidebar.button(
    "Summarise my notes",
    use_container_width=True
):

    try:
        with st.spinner("Loading and summarising your notes..."):

            # Load PDF and TXT documents
            documents = load_all("data")

            if not documents:
                st.sidebar.warning(
                    "No PDF or TXT files found in the data folder."
                )

            else:
                # Divide document content into chunks
                chunks = []

                for doc in documents:

                    text = doc.page_content.strip()

                    if text:
                        for start in range(0, len(text), 4000):
                            chunks.append(
                                text[start:start + 4000]
                            )

                if not chunks:
                    st.warning(
                        "No readable text found in your documents."
                    )

                else:
                    # MAP: Summarise each chunk
                    partial_summaries = summarise_chain.batch(
                        [
                            {"text": chunk}
                            for chunk in chunks
                        ]
                    )

                    # REDUCE: Combine partial summaries
                    combined_text = "\n\n".join(
                        partial_summaries
                    )

                    final_summary = summarise_chain.invoke(
                        {"text": combined_text}
                    )

                    st.session_state.notes_summary = final_summary

    except Exception as e:
        st.error(
            f"Document summarisation error: {e}"
        )


# --------------------------------
# 6. EXPLAIN BUTTON
# --------------------------------

if st.sidebar.button(
    "Explain",
    use_container_width=True
):

    if topic.strip():

        try:
            with st.spinner("Preparing your explanation..."):

                result = study_chain.invoke({
                    "level": "college",
                    "topic": topic
                })

                st.session_state.explanation = result

        except Exception as e:
            st.error(f"Explanation error: {e}")

    else:
        st.sidebar.warning(
            "Please enter a topic first."
        )


# --------------------------------
# 7. FLASHCARDS BUTTON
# --------------------------------

if st.sidebar.button(
    "Flashcards",
    use_container_width=True
):

    if topic.strip():

        try:
            with st.spinner("Generating flashcards..."):

                result = make_flashcards(topic)

                st.session_state.flashcards = result
                st.session_state.flashcard_topic = topic

        except Exception as e:
            st.error(f"Flashcard error: {e}")

    else:
        st.sidebar.warning(
            "Please enter a topic first."
        )


# --------------------------------
# 8. CLEAR CHAT BUTTON
# --------------------------------

if st.sidebar.button(
    "Clear Chat",
    use_container_width=True
):

    st.session_state.history = [SYSTEM_MESSAGE]


# --------------------------------
# 9. DISPLAY NOTES SUMMARY
# --------------------------------

if st.session_state.notes_summary is not None:

    st.subheader("📚 Summary of Your Notes")

    st.write(
        st.session_state.notes_summary
    )


# --------------------------------
# 10. DISPLAY EXPLANATION
# --------------------------------

if st.session_state.explanation is not None:

    st.subheader("📖 Topic Explanation")

    st.write(
        st.session_state.explanation
    )


# --------------------------------
# 11. DISPLAY FLASHCARDS
# --------------------------------

if st.session_state.flashcards is not None:

    st.subheader(
        f"🗂️ Flashcards: {st.session_state.flashcard_topic}"
    )

    for number, card in enumerate(
        st.session_state.flashcards.cards,
        start=1
    ):

        with st.expander(
            f"Flashcard {number}: {card.question}"
        ):

            st.write("**Answer:**")
            st.write(card.answer)


# --------------------------------
# 12. DISPLAY CHAT HISTORY
# --------------------------------

st.subheader("💬 Chat with StudyBuddy")

for message in st.session_state.history[1:]:

    if isinstance(message, HumanMessage):

        with st.chat_message("user"):
            st.write(message.content)

    elif isinstance(message, AIMessage):

        with st.chat_message("assistant"):
            st.write(message.content)


# --------------------------------
# 13. CHAT INPUT
# --------------------------------

prompt = st.chat_input(
    "Ask me anything you are studying..."
)

if prompt:

    try:

        with st.spinner("StudyBuddy is thinking..."):

            reply, updated_history = chat(
                st.session_state.history,
                prompt
            )

            st.session_state.history = updated_history

        with st.chat_message("user"):
            st.write(prompt)

        with st.chat_message("assistant"):
            st.write(reply)

    except Exception as e:

        st.error(
            f"Chat error: {e}"
        )
