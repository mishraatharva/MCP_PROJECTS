import os
from langchain_groq import ChatGroq
from  dotenv import load_dotenv

load_dotenv()

client = ChatGroq(model="meta-llama/llama-4-maverick-17b-128e-instruct",temperature=0)


def get_llm_insights(data) -> str:
    prompt = f"""
    you are a helpfull system agent andlyze my data and give me a response
    {data}
    """
    response =  client.invoke(prompt)
    return response