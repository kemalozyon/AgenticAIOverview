from dotenv import load_dotenv
from openai import OpenAI
import json

load_dotenv()
client = OpenAI()

SYSTEM_PROMPT = """
You should only answer coding-related questions.

Output JSON exactly in this format:
{
  "code": string or null,
  "isCodingQuestion": boolean
}
"""

prompt = input("Enter a prompt: ")

response = client.chat.completions.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": prompt}
    ]
)


myDict = json.loads(response.choices[0].message.content)
# if it is a coding sample then it will write it to sample folder...
if(myDict["isCodingQuestion"]):
    with open("./sample/test.py", "w") as f:
        f.write(myDict["code"])
        f.close()



