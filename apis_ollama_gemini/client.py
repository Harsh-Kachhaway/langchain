import requests
import streamlit as st
def get_gemini_responst(input_text):
    respose=requests.post("http://localhost:8000/poem/invoke",
                          json={"input":{"topic":input_text}})
    return respose.json()['output']["content"][1]['text']
def get_ollama_responst(input_text):
    respose=requests.post("http://localhost:8000/essay/invoke",
                          json={"input":{"topic":input_text}})
    return respose.json()['output']

st.title('langchain Demo')
input_text1 = st.text_input("eassy")
input_text2 = st.text_input("poem")
if input_text1:
    st.write(get_ollama_responst(input_text1))
if input_text2:
    st.write(get_gemini_responst(input_text2))