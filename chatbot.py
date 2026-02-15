import os 
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

def ask_llm(question, context):
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages = [
            {"role": "system", "content": "You are an assistant who should manage clinical cases"},
            {"role": "user", "content": f"Cases: \n {context} \n\nQuestion: {question}"}
        ]
    )
    return response.choices[0].message.content