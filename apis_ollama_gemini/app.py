from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langserve import add_routes
import uvicorn
import os 
from langchain_community.llms import Ollama
from dotenv import load_dotenv
load_dotenv()
os.environ['GOOGLE_API_KEY']=os.getenv('GOOGLE_API_KEY')

app = FastAPI(
    title='langchain',
    version="1.0",
    description="a simple apis"
)

add_routes(
    app,
    ChatGoogleGenerativeAI(model ="gemma-4-31b-it"),
    path="/gemini"
)

model = ChatGoogleGenerativeAI(model ="gemma-4-31b-it")
llm = Ollama(model ="llama3:latest")

prompt1 = ChatPromptTemplate.from_template("write me an essay about {topic} in 100 words")
prompt2 = ChatPromptTemplate.from_template("write me an poem about {topic} in 100 words which can be understaand by 5 year old")

add_routes(
    app,
    prompt1|llm,
    path="/essay"
)

add_routes(
    app,
    prompt2|model,
    path="/poem"
)

if __name__ == "__main__":
    uvicorn.run(app,host="localhost",port=8000)