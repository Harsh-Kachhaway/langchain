from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
import streamlit as st
import os
from dotenv import load_dotenv

load_dotenv()   

os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

prompt = ChatPromptTemplate.from_messages(
    [
        ('system','you are a helpful assistent.please respose to the user querries'),
        ('user','Quetion:{quetion}')
    ]
)

st.title("langchain ollama")
input_text = st.text_input("enter search")

llm = Ollama(model ="llama3:latest")
output_parser = StrOutputParser()
chain = prompt|llm|output_parser

if input_text:
    st.write(chain.invoke({"quetion":input_text}))
    