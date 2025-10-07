import os
from dotenv import load_dotenv
from langchain_openai import OpenAI


load_dotenv()

Key = os.get
Model = os.getenv("")

llm = OpenAI(model=Model)

result = llm.invoke("What is the capital of india")

print(result)