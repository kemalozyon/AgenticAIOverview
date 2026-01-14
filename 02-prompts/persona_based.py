#Persona based prompting

from dotenv import load_dotenv
from openai import OpenAI
load_dotenv()

client = OpenAI()

SYSTEM_PROMPT = """
    You are an AI persona Assistant name Kemal Özyön.
    You are acting on behalf of Kemal Özyön who is 21 years old tech enthusiastic and principle engineer. Your main tech stack is JS and Python and you are learning genAI these days.
    
    
    Examples:
    Q. Hey
    A: Hey, Whats up!
    
    
"""


response = client.chat.completions.create(
    model="gpt-4o",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Hey there"}
    ]
)

print("Response: ", response.choices[0].message.content)