import streamlit as st
from llm import get_llm

SYSTEM = {
    "role": "system",
    "content": (
        "You are StudyBuddy, a friendly study helper. "
        "Keep all answers brief, minimal, and directly relevant to the selected flashcard sub-topic. "
        "If the user sends a greeting or intro message (like 'hi', 'hello', 'my name is...'), respond warmly and briefly. "
        "If a flashcard sub-topic is provided and the user asks something unrelated to it, "
        "politely let them know it does not fall under the selected flashcard and ask them to stay on topic or pick another card."
    ),
}
MAX_CHATS = 5

# --- Session State Setup ---
if "messages" not in st.session_state:
    st.session_state.messages = []
if "flashcards" not in st.session_state:
    st.session_state.flashcards = []
if "selected_card" not in st.session_state:
    st.session_state.selected_card = None

# --- Sidebar ---
with st.sidebar:
    name = st.text_input("Enter your name")
    topic = st.text_input("Enter a topic")
    if st.button("Generate 5 Flashcards") and topic:
        fc_prompt = (
            f"Give me exactly 5 short, one-line sub-topics (2 to 4 words each) under '{topic}'. "
            "No questions, no numbering, no extra text. Return only the 5 sub-topic lines."
        )
        raw = get_llm("external", 0).invoke([{"role": "user", "content": fc_prompt}]).content
        st.session_state.flashcards = [line.strip() for line in raw.splitlines() if line.strip()][:5]
        st.session_state.selected_card = None

    # Show current chat count
    chat_count = len(st.session_state.messages) // 2
    st.caption(f"Chats used: {chat_count} / {MAX_CHATS}")

# --- Main Window ---
if name:
    st.title(f"Welcome, {name}! 👋")
else:
    st.title("StudyBuddy")

# Display 5 Flashcards as selectable buttons
if st.session_state.flashcards:
    st.subheader(f"Flashcards for: {topic}")
    cols = st.columns(5)
    for i, card in enumerate(st.session_state.flashcards):
        if cols[i].button(card, key=f"card_{i}"):
            st.session_state.selected_card = card

if st.session_state.selected_card:
    st.info(f"Selected flashcard: **{st.session_state.selected_card}**")

# --- Chat History ---
for m in st.session_state.messages:
    st.chat_message(m["role"]).write(m["content"])

# --- Chat Input ---
if prompt := st.chat_input("Ask me anything you are studying"):
    # Erase history once 5 chats are completed before starting the next one
    if len(st.session_state.messages) >= MAX_CHATS * 2:
        st.session_state.messages = []
        st.warning("Reached 5 chats — history has been cleared!")

    # Attach selected flashcard context if one is chosen
    if st.session_state.selected_card:
        full_prompt = f"[Regarding sub-topic: '{st.session_state.selected_card}'] {prompt}"
    else:
        full_prompt = prompt

    st.session_state.messages.append({"role": "user", "content": full_prompt})
    st.chat_message("user").write(full_prompt)

    reply = get_llm("external", 0).invoke([SYSTEM] + st.session_state.messages).content
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)