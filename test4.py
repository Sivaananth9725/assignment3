import streamlit as st
from groq import Groq

# ---------------- PAGE CONFIG ----------------
st.set_page_config(page_title="Chatbox", layout="wide")

# ---------------- SESSION STATE ----------------
if "history" not in st.session_state:
    st.session_state.history = []

# ---------------- GROQ CLIENT ----------------
client = Groq(
    api_key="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"
)

# ---------------- UI ----------------
st.subheader("💬 Chatbox")

# Show chat history
for chat in st.session_state.history:
    emoji = "🧑‍💻" if chat["role"] == "user" else "🤖"
    st.markdown(f"{emoji} **{chat['message']}**")
    st.divider()

# ---------------- INPUT ----------------
col1, col2 = st.columns([5, 1])

with col1:
    user_message = st.text_input(
        "",
        placeholder="Type something..."
    )

with col2:
    send = st.button("Send")

# ---------------- LOGIC ----------------
if send and user_message.strip():

    # Save user message
    st.session_state.history.append({
        "role": "user",
        "message": user_message
    })

    # Call Groq
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a friendly assistant."},
            {"role": "user", "content": user_message}
        ]
    )

    result = response.choices[0].message.content

    # Save AI response
    st.session_state.history.append({
        "role": "ai",
        "message": result
    })

    st.rerun()
