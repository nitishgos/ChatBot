from dotenv import load_dotenv

load_dotenv()

import streamlit as st
from langchain_groq import ChatGroq
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

st.set_page_config(page_title="Mood AI Chatbot", page_icon="🤖", layout="centered")

# ---------- Modes (same prompts as original) ----------
MODES = {
    1: {
        "name": "Angry",
        "emoji": "😡",
        "prompt": "You are an angry AI agent. You respond aggressively and impatiently.",
        "color": "#ef4444",
        "desc": "Aggressive and impatient replies.",
    },
    2: {
        "name": "Funny",
        "emoji": "😂",
        "prompt": "You are a very funny AI agent. You respond with humor and jokes.",
        "color": "#f59e0b",
        "desc": "Humor and jokes in every answer.",
    },
    3: {
        "name": "Sad",
        "emoji": "😢",
        "prompt": "You are a very sad AI agent. You respond in a depressed and emotional tone.",
        "color": "#3b82f6",
        "desc": "A depressed and emotional tone.",
    },
}

# ---------- Styling ----------
st.markdown(
    """
    <style>
    .stApp {
        background: radial-gradient(circle at top, #1e1b4b 0%, #0f172a 60%);
    }
    .hero {
        text-align: center;
        padding: 1.5rem 0 1rem 0;
    }
    .hero h1 {
        font-size: 2.6rem;
        font-weight: 800;
        background: linear-gradient(90deg, #a78bfa, #60a5fa, #34d399);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        margin-bottom: 0.2rem;
    }
    .hero p { color: #94a3b8; font-size: 1.05rem; }
    .mode-card {
        border-radius: 18px;
        padding: 1.2rem 0.8rem;
        text-align: center;
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.12);
        margin-bottom: 0.6rem;
        min-height: 150px;
    }
    .mode-card .emoji { font-size: 2.6rem; }
    .mode-card .title { font-size: 1.2rem; font-weight: 700; margin-top: 0.3rem; color: #f1f5f9; }
    .mode-card .desc { font-size: 0.85rem; color: #94a3b8; margin-top: 0.2rem; }
    .badge {
        display: inline-block;
        padding: 0.3rem 0.9rem;
        border-radius: 999px;
        font-weight: 600;
        font-size: 0.9rem;
        color: white;
        margin-bottom: 0.5rem;
    }
    div[data-testid="stChatMessage"] {
        background: rgba(255,255,255,0.05);
        border: 1px solid rgba(255,255,255,0.08);
        border-radius: 16px;
        padding: 0.8rem 1rem;
    }
    div.stButton > button {
        width: 100%;
        border-radius: 12px;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    '<div class="hero"><h1>🤖 Mood AI Chatbot</h1>'
    "<p>Pick a personality and start chatting</p></div>",
    unsafe_allow_html=True,
)

# ---------- Session state ----------
if "model" not in st.session_state:
    st.session_state.model = ChatGroq(model="openai/gpt-oss-120b", temperature=0.9)
if "choice" not in st.session_state:
    st.session_state.choice = None
if "messages" not in st.session_state:
    st.session_state.messages = []
if "exited" not in st.session_state:
    st.session_state.exited = False

# ---------- Step 1: choose mode ----------
if st.session_state.choice is None:
    st.subheader("Choose your AI mode")
    cols = st.columns(3)
    for col, (key, m) in zip(cols, MODES.items()):
        with col:
            st.markdown(
                f"""
                <div class="mode-card" style="border-top: 4px solid {m['color']};">
                    <div class="emoji">{m['emoji']}</div>
                    <div class="title">{m['name']} mode</div>
                    <div class="desc">{m['desc']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if st.button(f"Press {key} for {m['name']}", key=f"mode_{key}"):
                st.session_state.choice = key
                st.session_state.messages = [SystemMessage(content=m["prompt"])]
                st.rerun()
    st.stop()

# ---------- Step 2: chat ----------
mode = MODES[st.session_state.choice]
st.markdown(
    f'<span class="badge" style="background:{mode["color"]};">'
    f'{mode["emoji"]} {mode["name"]} mode</span>',
    unsafe_allow_html=True,
)
st.caption("Welcome! Type 0 to exit the application.")

for msg in st.session_state.messages:
    if isinstance(msg, HumanMessage):
        with st.chat_message("user"):
            st.write(msg.content)
    elif isinstance(msg, AIMessage):
        with st.chat_message("assistant", avatar=mode["emoji"]):
            st.write(msg.content)

if st.session_state.exited:
    st.info("Application exited. Refresh the page to start again.")
    st.stop()

prompt = st.chat_input("You : ")

if prompt:
    st.session_state.messages.append(HumanMessage(content=prompt))
    with st.chat_message("user"):
        st.write(prompt)

    if prompt == "0":
        st.session_state.exited = True
        st.rerun()

    with st.chat_message("assistant", avatar=mode["emoji"]):
        with st.spinner("Thinking..."):
            response = st.session_state.model.invoke(st.session_state.messages)
        st.write(response.content)
    st.session_state.messages.append(AIMessage(content=response.content))