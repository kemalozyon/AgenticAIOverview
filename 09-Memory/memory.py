import os
from mem0 import Memory
from dotenv import load_dotenv
from openai import OpenAI
import json
from colorama import Fore, Back, Style, init

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

load_dotenv() #from .env
api_key = os.getenv("MEMO_API_KEY")
neo_uri = os.getenv("NEO4J_URI")
neo_user_name = os.getenv("NEO4J_USERNAME")
neo_passwd = os.getenv("NEO4J_PASSWORD")

config = {
    "vector_store": {
        "provider": "qdrant",
        "config": {"host": "localhost", "port": 6333}
    },
    "llm": {
        "provider": "openai",
        "config": {"api_key": OPENAI_API_KEY, "model": "gpt-4o"}
    },
    "embedder": {
        "provider": "openai",
        "config": {"api_key": OPENAI_API_KEY, "model": "text-embedding-3-small"}
    },
    "graph_store": {
        "privider": "neo4j",
        "config": {
            "url": neo_uri,
            "username": neo_user_name,
            "password": neo_passwd
        }
    }
    
}

client = OpenAI()

mem_client = Memory.from_config(config)
user_query = input("Your prompt to end the conversation(\"end\")👉 ")
while True:
    #Necessarry checks:
    if user_query == "end":
        break
    elif user_query == "":
        user_query = input("Your prompt to end the conversation(\"end\")👉 ")
        continue
    
    search_mem = mem_client.search(query=user_query, user_id="kemal")
    #print(search_mem["results"])
    
    memories = [
        f"ID: {mem.get('id')}\nMemory: {mem.get('memory')}" for mem in search_mem["results"]
    ]
    #print(memories)
    SYSTEM_PROMPT = f"""
        Here is the context about the user:
        {json.dumps(memories)}
    """
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role":"user", "content": user_query}
        ]
    )

    ai_response = response.choices[0].message.content

    print("🤖 "+Fore.GREEN + ai_response + Style.RESET_ALL)

    mem_client.add(
        user_id="kemal",
        messages=[
            {"role": "user", "content": user_query},
            {"role": "assistant", "content": ai_response}
        ]
    )

    print("Memory has been saved!..")
    user_query = input("Your prompt to end the conversation(\"end\")👉 ")
