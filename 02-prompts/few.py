#Few shot prompting
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI()

#Directly giving the inst to the model and few examples to the model
SYSTEM_PROMPT = """You should only and only ans the coding related questions. Do not answer the questions other than related to coding!

Examples:
Q: Can you explain the a + b whole square?
A: Sorry, I can only help with coding related questions.

Q: Hey, Write a code in python for adding two numbers.
A: def add(a, b):
        return a + b

"""

response = client.chat.completions.create(
    model="chatgpt-4o-latest",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": ""}
    ]
)

print(response.choices[0].message.content)
