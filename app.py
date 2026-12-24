
from monitoring.logs import log_event
import time
import streamlit as st
import os
import product
import json
import re
from datetime import datetime


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Electronics & Robotics Help Desk",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Electronics & Robotics Help Desk")
st.caption("AI-Powered Technical Assistant | Electronics and Robotics")

st.info(
    "Ask questions about ESP32, sensors, motor drivers, "
    "OpenCV, and other electronics and robotics topics."
)


# ==========================================
# API KEY CONFIGURATION
# ==========================================

# Load local .env if present (never committed) without extra dependencies
_env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".env")
if os.path.isfile(_env_path):
    with open(_env_path, encoding="utf-8") as _ef:
        for _line in _ef:
            _line = _line.strip()
            if _line and not _line.startswith("#") and "=" in _line:
                _k, _v = _line.split("=", 1)
                os.environ.setdefault(_k.strip(), _v.strip())

try:
    if "LLM_API_KEY" in st.secrets:
        os.environ["LLM_API_KEY"] = st.secrets["LLM_API_KEY"]
    if "GROQ_API_KEY" in st.secrets:
        os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]
except Exception:
    pass


# ==========================================
# PRIVACY AND FEEDBACK LOGGING
# ==========================================

LOG_FILE = "feedback.jsonl"


def mask_sensitive_data(text):
    """Mask common personal information before logging."""

    text = re.sub(
        r'\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b',
        '[EMAIL MASKED]',
        text,
        flags=re.IGNORECASE
    )

    text = re.sub(
        r'\b\d{13}\b',
        '[CNIC MASKED]',
        text
    )

    text = re.sub(
        r'\b(?:\+92|0092|0)?3\d{9}\b',
        '[PHONE MASKED]',
        text
    )

    return text


def save_feedback(question, feedback):
    """Save privacy-masked user feedback."""

    record = {
        "timestamp": datetime.now().isoformat(),
        "question": mask_sensitive_data(question),
        "feedback": feedback
    }

    with open(LOG_FILE, "a", encoding="utf-8") as file:
        file.write(json.dumps(record) + "\n")

    # Structured monitoring log: do not include question text
    log_event(
        "user_feedback",
        feedback=feedback
    )


# ==========================================
# ANSWER FORMATTING
# ==========================================

def format_answer(text):
    """Format LaTeX equations for Streamlit."""

    text = text.replace(r"\[", "$$")
    text = text.replace(r"\]", "$$")

    # Convert standalone square-bracket equations
    text = re.sub(
        r"(?m)^\s*\[\s*(.*?)\s*\]\s*$",
        r"$$\n\1\n$$",
        text
    )

    return text


# ==========================================
# SESSION STATE
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "pending_action" not in st.session_state:
    st.session_state.pending_action = None

if "last_question" not in st.session_state:
    st.session_state.last_question = ""

if "last_answer" not in st.session_state:
    st.session_state.last_answer = None

if "cancellation_message" not in st.session_state:
    st.session_state.cancellation_message = False


# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.header("About the Project")

    st.write(
        "This assistant uses Retrieval-Augmented Generation "
        "(RAG) and an AI agent to answer technical questions."
    )

    st.divider()

    st.subheader("Available Features")

    st.write("📚 Search technical PDF documents")
    st.write("🧮 Ohm's Law calculations")
    st.write("📏 HC-SR04 distance calculations")
    st.write("📝 Save calculation notes with confirmation")

    st.divider()

    if st.button("Clear Chat"):

        st.session_state.messages = []
        st.session_state.pending_action = None
        st.session_state.last_question = ""
        st.session_state.last_answer = None

        log_event("chat_cleared")

        st.rerun()


# ==========================================
# DISPLAY CHAT HISTORY
# ==========================================

for index, message in enumerate(st.session_state.messages):

    with st.chat_message(message["role"]):

        st.markdown(format_answer(message["content"]))

        if message["role"] == "assistant" and message.get("sources"):

            st.subheader("📚 Retrieved Sources")

            for i, source in enumerate(message["sources"], start=1):

                with st.expander(
                    f"{i}. {source.get('source', 'Unknown')} "
                    f"- Page {source.get('page', 'N/A')}"
                ):

                    st.write(source.get("text", ""))


# ==========================================
# USER INPUT AND AI RESPONSE
# ==========================================

question = st.chat_input(
    "Ask an electronics or robotics question..."
)

if question:

    st.session_state.messages.append({
        "role": "user",
        "content": question
    })

    st.session_state.last_question = question
    st.session_state.pending_action = None

    with st.chat_message("user"):
        st.markdown(question)

    with st.chat_message("assistant"):

        with st.spinner(
            "Searching documents and preparing an answer..."
        ):

            try:

                history = st.session_state.messages[:-1][-8:]

                # Measure response time
                start_time = time.perf_counter()

                result = product.answer(
                    question,
                    history=history
                )

                latency_ms = round(
                    (time.perf_counter() - start_time) * 1000
                )

                answer_text = result.get(
                    "answer",
                    "Sorry, I could not generate an answer."
                )

                sources = result.get("sources", [])
                pending_action = result.get("pending_action")

                # ==========================================
                # TASK 5.1: STRUCTURED ANSWER LOGGING
                # ==========================================

                log_event(
                    "answer",
                    latency_ms=latency_ms,
                    sources=len(sources),
                    question_len=len(question),
                    answer_len=len(answer_text)
                )

                # Display AI answer
                st.markdown(format_answer(answer_text))

                # Display retrieved document sources
                st.subheader("📚 Retrieved Sources")

                if sources:

                    for i, source in enumerate(sources, start=1):

                        with st.expander(
                            f"{i}. {source.get('source', 'Unknown')} "
                            f"- Page {source.get('page', 'N/A')}"
                        ):

                            st.write(source.get("text", ""))

                else:

                    st.warning(
                        "No document sources were returned."
                    )

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer_text,
                    "sources": sources
                })

                st.session_state.last_answer = {
                    "question": question,
                    "answer": answer_text
                }

                # Store pending action
                if pending_action:
                    st.session_state.pending_action = pending_action

            except Exception as error:

                error_message = (
                    "Something went wrong while processing your question. "
                    "Please try again."
                )

                # Log error type without sensitive information
                log_event(
                    "application_error",
                    error_type=type(error).__name__
                )

                st.error(error_message)

                print(
                    f"Application error: {error}",
                    flush=True
                )

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": error_message,
                    "sources": []
                })


# ==========================================
# ACTION CONFIRMATION
# ==========================================

if st.session_state.pending_action:

    action = st.session_state.pending_action

    st.divider()

    st.subheader("Confirmation Required")

    st.warning(
        action.get(
            "summary",
            "The assistant wants to perform an action."
        )
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button("Confirm Action", type="primary"):

            with st.spinner("Executing confirmed action..."):

                try:

                    action_result = product.execute_action(action)

                    # Log successful action without its private content
                    log_event(
                        "action_executed",
                        status="success"
                    )

                    st.success(action_result)

                    st.session_state.messages.append({
                        "role": "assistant",
                        "content": f"Action result: {action_result}",
                        "sources": []
                    })

                except Exception as error:

                    log_event(
                        "action_error",
                        error_type=type(error).__name__
                    )

                    st.error(
                        "The action could not be completed. "
                        "Please try again."
                    )

                    print(
                        f"Action error: {error}",
                        flush=True
                    )

            st.session_state.pending_action = None
            st.rerun()

    with col2:

        if st.button("Cancel Action"):

            log_event("action_cancelled")

            st.session_state.pending_action = None
            st.session_state.cancellation_message = True

            st.rerun()


# ==========================================
# CANCELLATION MESSAGE
# ==========================================

if st.session_state.cancellation_message:

    st.info("Action cancelled. No action was executed.")

    st.session_state.cancellation_message = False


# ==========================================
# USER FEEDBACK
# ==========================================

if st.session_state.last_answer:

    st.divider()

    st.subheader("Was this answer helpful?")

    consent = st.checkbox(
        "I agree to submit anonymous, privacy-masked feedback "
        "to help evaluate this project."
    )

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "👍 Helpful",
            disabled=not consent
        ):

            save_feedback(
                st.session_state.last_question,
                "positive"
            )

            st.success("Thank you for your feedback!")

            st.session_state.last_answer = None

            st.rerun()

    with col2:

        if st.button(
            "👎 Not Helpful",
            disabled=not consent
        ):

            save_feedback(
                st.session_state.last_question,
                "negative"
            )

            st.success(
                "Thank you. Your feedback has been recorded."
            )

            st.session_state.last_answer = None

            st.rerun()


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "Electronics & Robotics Help Desk | "
    "Introduction to Applied AI | Quaid-i-Azam University"
)
