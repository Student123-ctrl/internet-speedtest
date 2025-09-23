# o.py - Streamlit AI Bot

import streamlit as st
import openai  # fixed import for OpenAI >=1.0.0

# --------------------
# OpenAI setup
# --------------------
openai.api_key = "0ba3bd48af491574a377b9bafe76aec0"  # your API key
client = openai  # use openai directly

# --------------------
# Streamlit page config
# --------------------
st.set_page_config(page_title="Muhammad's Chat Bot", page_icon="🤖")

st.title("🤖 Muhammad's Chat Bot (Streamlit)")

# Initialize chat history in session state
if "conversation" not in st.session_state:
    st.session_state.conversation = [{"role": "system", "content": "You are a helpful assistant."}]
if "chat_display" not in st.session_state:
    st.session_state.chat_display = []

# --------------------
# User input
# --------------------
user_input = st.text_input("You:", "")

if st.button("Send") and user_input:
    # Add user message
    st.session_state.chat_display.append(("user", user_input))
    st.session_state.conversation.append({"role": "user", "content": user_input})

    # GPT Call
    with st.spinner("Bot is typing..."):
        try:
            resp = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=st.session_state.conversation,
                max_tokens=150
            )
            bot_reply = resp.choices[0].message.content
        except Exception as e:
            bot_reply = f"⚠ Error: {e}"

    # Add bot reply
    st.session_state.conversation.append({"role": "assistant", "content": bot_reply})
    st.session_state.chat_display.append(("bot", bot_reply))

# --------------------
# Display chat
# --------------------
for sender, msg in st.session_state.chat_display:
    if sender == "user":
        st.markdown(f"**You:** {msg}")
    else:
        st.markdown(f"**Bot:** {msg}")
