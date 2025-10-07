import os
from langchain_openai import ChatOpenAI
from langchain_ollama import ChatOllama
from dotenv import load_dotenv

load_dotenv()
Model = os.getenv("Ollama_Model")

model = ChatOllama(model=Model, temperature=2)

result = model.invoke("Write a 5 line poem on cricket")

print(result.content)