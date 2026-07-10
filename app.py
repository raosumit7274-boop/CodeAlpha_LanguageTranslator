import streamlit as st
from deep_translator import GoogleTranslator

st.title("🌍 Language Translator")

text = st.text_area("Enter Text")

if st.button("Translate"):
    if text:
        translated = GoogleTranslator(source="auto", target="hi").translate(text)
        st.success("Translation")
        st.write(translated)
    else:
        st.warning("Please enter text.")