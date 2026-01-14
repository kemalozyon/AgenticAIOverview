from openai import OpenAI

client = OpenAI()

SYSTEM_PROMPT = "You should only and only ans the coding related questions. Do not answer the questions other than related to coding!"

text = input("Enter a prompt: ")

while text.lower() != "end":
    response = client.chat.completions.create(
        model="gpt-5-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "developer", "content": "You are a helpful assistant."},
            {"role": "user", "content": text}
        ],
    )
    print(response.choices[0].message.content)
    text = input("Enter prompt: ")
    






