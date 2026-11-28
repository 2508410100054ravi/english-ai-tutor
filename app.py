import requests
import streamlit as st

st.set_page_config(
    page_title="My AI English Tutor", page_icon="🗣️", layout="centered"
)

st.title("🗣️ My Personal AI English Tutor")
st.write(
    "Baat karne ke liye niche apni API key daalo. Phir daily practice shuru karo!"
)

with st.sidebar:
  st.header("Settings")
  api_key = st.text_input("Google AI Studio API Key:", type="password")
  if st.button("Clear Chat"):
    st.session_state.pop("messages", None)
    st.rerun()

if not api_key:
  st.warning("⚠️ Please enter your API Key in the sidebar to start.")
else:
  url = "https://generativelanguage.googleapis.com/v1beta/openai/chat/completions"
  headers = {
      "Authorization": f"Bearer {api_key}",
      "Content-Type": "application/json",
  }

  if "messages" not in st.session_state:
    st.session_state.messages = [{
        "role": "system",
        "content": (
            "You are a friendly and expert English tutor. We will have a"
            " natural conversation in English. If I make any grammar,"
            " vocabulary, or sentence structure mistakes, politely correct me at"
            " the end of your reply. Give me a score out of 10 for my"
            " sentence. Always end with a follow-up question to keep the"
            " conversation going."
        ),
    }]

  for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
      st.write(msg["content"])

  if prompt := st.chat_input("Type your message in English here..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
      st.write(prompt)

    data = {
        "model": "gemini-3.8-flash",
        "messages": st.session_state.messages,
        "temperature": 0.7,
    }

    with st.spinner("Tutor is typing..."):
      try:
        response = requests.post(url, headers=headers, json=data, timeout=20)
        if response.status_code == 200:
          ai_reply = response.json()["choices"][0]["message"]["content"]
          st.session_state.messages.append(
              {"role": "assistant", "content": ai_reply}
          )
          with st.chat_message("assistant"):
            st.write(ai_reply)
        else:
          st.error(f"API Error: {response.text}")
      except Exception as e:
        st.error(f"Request Error: {e}")
