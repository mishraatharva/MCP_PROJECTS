import os
from dotenv import load_dotenv
load_dotenv()
# from openai import OpenAI
from langchain_groq import ChatGroq

# client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

llm = ChatGroq(model="meta-llama/llama-4-maverick-17b-128e-instruct",temperature=0)

def get_diagnosis(symptoms: list[str]) -> str:
    prompt = f"Patient has symptoms: {', '.join(symptoms)}. Suggest possible medical diagnoses.suggest me a possible cure for the same"
    response =  llm.invoke(prompt)
    return response