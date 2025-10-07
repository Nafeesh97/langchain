from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv
import os

load_dotenv()

key = os.getenv("HF_ACCESS_KEY")

llm = HuggingFaceEndpoint(
    repo_id="Qwen/Qwen3-Next-80B-A3B-Instruct",
    task="text-generation",
    huggingfacehub_api_token=key
)

model = ChatHuggingFace(llm=llm, api_key=key)

result = model.invoke("What is the capital of India")

print(result.content)