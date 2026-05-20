import streamlit as st
import pyttsx3
import os
import time

st.title("Text To Speech App")

text = st.text_area("Enter Text")

if st.button("Convert to Speech"):

    # unique file name
    filename = f"audio_{int(time.time())}.mp3"

    engine = pyttsx3.init()

    engine.setProperty('rate', 150)
    engine.setProperty('volume', 0.8)

    voices = engine.getProperty('voices')

    # Male voice
    engine.setProperty('voice', voices[1].id)

    # Save audio
    engine.save_to_file(text, filename)

    engine.runAndWait()

    st.success("Audio Generated Successfully")

    # Play audio
    audio_file = open(filename, 'rb')
    st.audio(audio_file.read(), format='audio/mp3')