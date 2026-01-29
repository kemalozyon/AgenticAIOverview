from openai import OpenAI
from dotenv import load_dotenv
import requests
import os
load_dotenv()


def run_command(cmd : str):
    result = os.system(cmd)
    return result
    

def get_weather(city: str) -> str:
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    response = requests.get(url)
    if response.status_code == 200:
        return f"The weather in {city.capitalize} is {response.text}"
    return "Something went wrong"


def main():
    user_query = input("> ")
    response = client.chat.completions.create(
        model="gpt-4",
        messages=[
            {"role": "user", "content": user_query}
        ]
    )
    print(response.choices[0].message.content)

