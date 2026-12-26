import io

import os

import streamlit as st
from gtts import gTTS
from openai import OpenAI

from agent import ask_sync

st.title("HR/IT Helpdesk")
client = OpenAI(
    base_url="https://api.groq.com/openai/v1", api_key=os.environ["GROQ_API_KEY"]
)
history = st.session_state.setdefault("history", [])
for turn in history:
    st.chat_message(turn["role"]).write(turn["content"])

audio = st.audio_input("Ask by voice")
text = st.chat_input("Or type your question")
spoken = False

if audio and hash(audio.getvalue()) != st.session_state.get("last_audio"):
    st.session_state.last_audio = hash(audio.getvalue())
    text = client.audio.transcriptions.create(
        model="whisper-large-v3-turbo",
        file=("question.wav", io.BytesIO(audio.getvalue())),
    ).text
    spoken = True

if text:
    question, answer = ask_sync(text, history)
    st.chat_message("user").write(question)
    st.chat_message("assistant").write(answer)
    history += [
        {"role": "user", "content": question},
        {"role": "assistant", "content": answer},
    ]
    if spoken:
        speech = io.BytesIO()
        gTTS(answer.split("Source:")[0]).write_to_fp(speech)
        st.audio(speech.getvalue(), format="audio/mpeg", autoplay=True)
