
import streamlit as st
import requests


API_URL = "http://127.0.0.1:8000/ask"
HEALTH_URL = "http://127.0.0.1:8000/health"


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Atlas HR Assistant",
    page_icon="🤖",
    layout="wide"
)


# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>

.stApp {
    background-color: #F4F7FB;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
    max-width: 1100px;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background-color: #132238;
}

[data-testid="stSidebar"] * {
    color: #E8EEF7 !important;
}

.sidebar-brand {
    font-size: 25px;
    font-weight: 700;
    color: white;
    margin-bottom: 5px;
}

.sidebar-subtitle {
    color: #9FB3CA;
    font-size: 13px;
    margin-bottom: 30px;
}

.sidebar-section {
    color: #8CA5BF;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1px;
    margin-top: 25px;
}

/* Header */

.hero-title {
    font-size: 34px;
    font-weight: 750;
    color: #132238;
    margin-bottom: 4px;
}

.hero-subtitle {
    color: #64748B;
    font-size: 16px;
}

/* Cards */

.info-card {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 22px;
    margin-bottom: 15px;
}

.welcome-card {
    background: linear-gradient(135deg, #FFFFFF, #EAF4F8);
    border: 1px solid #D8E7EF;
    border-radius: 20px;
    padding: 30px;
    margin-top: 20px;
    margin-bottom: 25px;
}

.card-title {
    color: #132238;
    font-size: 19px;
    font-weight: 700;
}

.card-description {
    color: #64748B;
    font-size: 14px;
}

/* Chat */

[data-testid="stChatMessage"] {
    background: white;
    border: 1px solid #E2E8F0;
    border-radius: 16px;
    padding: 18px;
    margin-bottom: 15px;
}

/* Chat input */

[data-testid="stChatInput"] {
    border-radius: 15px;
}

/* Buttons */

.stButton > button {
    border-radius: 12px;
    border: 1px solid #D7E3EC;
    background-color: white;
    color: #17324D;
    min-height: 48px;
    transition: all 0.2s ease;
}

.stButton > button:hover {
    border-color: #159A9C;
    color: #087E80;
    background-color: #F0FAFA;
}

/* Sources */

.source-label {
    color: #64748B;
    font-size: 12px;
}

.footer {
    text-align: center;
    color: #94A3B8;
    font-size: 12px;
    margin-top: 40px;
}

</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.markdown(
        '<div class="sidebar-brand">ATLAS</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="sidebar-subtitle">Digital Solutions</div>',
        unsafe_allow_html=True
    )

    st.markdown("---")

    st.markdown("### 🤖 HR Assistant")

    st.caption(
        "Your internal assistant for company policies, "
        "leave, working hours and employee benefits."
    )

    st.markdown(
        '<div class="sidebar-section">Knowledge base</div>',
        unsafe_allow_html=True
    )

    st.markdown("📚 Employee Handbook")
    st.markdown("🔎 Semantic Search")
    st.markdown("📄 Source References")

    st.markdown("---")

    # Check backend availability
    try:
        health_response = requests.get(
            HEALTH_URL,
            timeout=2
        )

        if health_response.ok:
            st.success("API Connected")
        else:
            st.warning("API Unavailable")

    except requests.exceptions.RequestException:
        st.error("API Disconnected")

    st.markdown("---")

    if st.button("🗑️ Clear conversation", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.caption("Atlas HR Assistant · Local AI Demo")


# ---------------- MAIN HEADER ----------------

col1, col2 = st.columns([5, 1])

with col1:
    st.markdown(
        '<div class="hero-title">HR Knowledge Assistant</div>',
        unsafe_allow_html=True
    )

    st.markdown(
        '<div class="hero-subtitle">'
        'Find answers to your company HR questions.'
        '</div>',
        unsafe_allow_html=True
    )

with col2:
    st.markdown("### 🛡️")
    st.caption("Internal AI")


st.markdown("---")


# ---------------- CHAT HISTORY ----------------

if "messages" not in st.session_state:
    st.session_state.messages = []


def display_sources(sources):

    if not sources:
        st.caption("No document references available.")
        return

    for index, source in enumerate(sources, start=1):

        with st.expander(
            f"📄 Reference {index} · Page {source.get('page', 'N/A')}"
        ):

            st.markdown(
                f"**Document:** {source.get('source', 'N/A')}"
            )

            st.markdown(
                f"**Chapter:** {source.get('chapter') or 'N/A'}"
            )

            st.markdown(
                f"**Section:** {source.get('section') or 'N/A'}"
            )

            st.markdown(
                f"**Page:** {source.get('page') or 'N/A'}"
            )


def ask_api(question):

    response = requests.post(
        API_URL,
        json={"question": question},
        timeout=2000
    )

    response.raise_for_status()

    return response.json()


for message in st.session_state.messages:

    with st.chat_message(
        message["role"],
        avatar="👤" if message["role"] == "user" else "🤖"
    ):

        st.markdown(message["content"])

        if message["role"] == "assistant":
            with st.expander("📚 View handbook references"):
                display_sources(message.get("sources", []))


# ---------------- WELCOME SCREEN ----------------

if not st.session_state.messages:

    st.markdown("""
    <div class="welcome-card">

        <div style="font-size: 32px;">👋 Welcome to Atlas HR</div>

        <h3 style="color: #17324D;">
            How can I help you today?
        </h3>

        <p style="color: #64748B;">
            Ask a question about company policies and employee
            information. I'll search the employee handbook and
            provide an answer with references.
        </p>

    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Suggested questions")

    col1, col2 = st.columns(2)

    with col1:

        if st.button(
            "🕒  What are the standard working hours?",
            use_container_width=True
        ):
            st.session_state.messages.append({
                "role": "user",
                "content": "What are the standard working hours?"
            })

            st.session_state.pending_question = (
                "What are the standard working hours?"
            )

            st.rerun()

        if st.button(
            "🏖️  How many annual leave days do I get?",
            use_container_width=True
        ):
            st.session_state.messages.append({
                "role": "user",
                "content": "How many annual leave days do I get?"
            })

            st.session_state.pending_question = (
                "How many annual leave days do I get?"
            )

            st.rerun()

    with col2:

        if st.button(
            "🏥  What employee benefits are available?",
            use_container_width=True
        ):
            st.session_state.messages.append({
                "role": "user",
                "content": "What employee benefits are available?"
            })

            st.session_state.pending_question = (
                "What employee benefits are available?"
            )

            st.rerun()

        if st.button(
            "📋  How do I request leave?",
            use_container_width=True
        ):
            st.session_state.messages.append({
                "role": "user",
                "content": "How do I request leave?"
            })

            st.session_state.pending_question = (
                "How do I request leave?"
            )

            st.rerun()


# ---------------- QUESTION INPUT ----------------

question = st.chat_input(
    "Ask a question about company HR policies..."
)

pending_question = st.session_state.pop(
    "pending_question",
    None
)

if question or pending_question:

    current_question = question or pending_question

    if question:

        st.session_state.messages.append({
            "role": "user",
            "content": current_question
        })

    with st.chat_message("user", avatar="👤"):
        st.markdown(current_question)

    with st.chat_message("assistant", avatar="🤖"):

        with st.spinner(
            "Searching the handbook and preparing your answer..."
        ):

            try:

                result = ask_api(current_question)

                answer = result["answer"]
                sources = result["sources"]

                st.markdown(answer)

                with st.expander("📚 View handbook references"):
                    display_sources(sources)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer,
                    "sources": sources
                })

            except requests.exceptions.Timeout:

                st.error(
                    "The AI response timed out. "
                    "Please try again."
                )

            except requests.exceptions.ConnectionError:

                st.error(
                    "Could not connect to the HR Assistant API. "
                    "Make sure the FastAPI server is running."
                )

            except requests.exceptions.RequestException as error:

                st.error(f"API request failed: {error}")

            except (KeyError, ValueError):

                st.error(
                    "The API returned an unexpected response."
                )


# ---------------- FOOTER ----------------

st.markdown("""
<div class="footer">
    Atlas Digital Solutions · Internal HR Knowledge Assistant
    <br>
    Powered by Retrieval-Augmented Generation
</div>
""", unsafe_allow_html=True)
