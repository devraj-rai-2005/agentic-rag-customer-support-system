import uuid
import requests
import streamlit as st


# --------------------------------------------------
# Page Config
# --------------------------------------------------

st.set_page_config(
    page_title="Agentic Customer Support",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Agentic Customer Support System")
st.caption("Multi-Agent Customer Support powered by LangGraph + RAG")


# --------------------------------------------------
# Session State
# --------------------------------------------------

if "session_id" not in st.session_state:
    st.session_state.session_id = str(uuid.uuid4())

if "messages" not in st.session_state:
    st.session_state.messages = []


# --------------------------------------------------
# Sidebar
# --------------------------------------------------

with st.sidebar:
    st.header("Session")

    st.write(
        "**Session ID:**",
        st.session_state.session_id[:12] + "..."
    )

    st.write(
        "**User:**",
        "user1"
    )

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()


# --------------------------------------------------
# Display Chat History
# --------------------------------------------------

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

        if "confidence" in message:
            st.caption(
                f"Confidence: {message['confidence']:.0%}"
            )

        if "citations" in message and message["citations"]:
            st.write(
                "📚 Sources:",
                message["citations"]
            )


# --------------------------------------------------
# Chat Input
# --------------------------------------------------

query = st.chat_input(
    "Ask your question..."
)


# --------------------------------------------------
# Process Query
# --------------------------------------------------

if query:

    # User message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": query
        }
    )

    with st.chat_message("user"):
        st.write(query)

    # Assistant response
    with st.chat_message("assistant"):

        with st.spinner(
            "Thinking..."
        ):

            try:

                response = requests.post(
                    "http://localhost:8000/chat",
                    json={
                        "user_id": "user1",
                        "session_id": st.session_state.session_id,
                        "message": query
                    },
                    timeout=120
                )

                # Backend error
                if response.status_code != 200:
                    st.error(
                        f"Backend Error: {response.text}"
                    )
                    st.stop()

                result = response.json()

                response_text = result.get(
                    "response",
                    "No response generated."
                )

                confidence = result.get(
                    "confidence",
                    0
                )

                citations = result.get(
                    "citations",
                    []
                )

                escalate = result.get(
                    "escalate",
                    False
                )

                st.write(response_text)

                st.caption(
                    f"Confidence: {confidence:.0%}"
                )

                if citations:
                    st.write(
                        "📚 Sources:",
                        citations
                    )

                if escalate:
                    st.error(
                        "⚠️ Escalated to Human Support"
                    )

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": response_text,
                        "confidence": confidence,
                        "citations": citations
                    }
                )

            except requests.exceptions.ConnectionError:

                st.error(
                    "Cannot connect to FastAPI server.\n\n"
                    "Make sure:\n"
                    "- Redis is running\n"
                    "- FastAPI is running on port 8000"
                )

            except Exception as e:

                st.error(
                    f"Error: {str(e)}"
                )