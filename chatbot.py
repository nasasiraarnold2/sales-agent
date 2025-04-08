import json
import openai
from dotenv import load_dotenv
import os

load_dotenv()
openai.api_key = os.getenv("OPENAI_API_KEY")

with open("knowledge_base.json") as f:
    knowledge_base = json.load(f)

def generate_prompt(user_input, business_type):
    context = knowledge_base[business_type]
    return f"""
You are a helpful customer support AI for a {business_type} business. Here is the business context:
{json.dumps(context)}

Answer this customer query:
Customer: "{user_input}"
"""

def get_response(user_input, business_type):
    prompt = generate_prompt(user_input, business_type)
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=[{"role": "system", "content": prompt}]
    )
    return response.choices[0].message['content']
