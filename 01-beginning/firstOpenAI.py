from openai import OpenAI

client = OpenAI()

text = input("Enter a prompt: ")

while text.lower() != "end":
    response = client.chat.completions.create(
        model="gpt-5-mini",
        messages=[
            {"role": "system", "content": "You are an expert in math and only and only answer the questions math related"},
            {"role": "developer", "content": "You are a helpful assistant."},
            {"role": "user", "content": text}
        ],
    )
    print(response.choices[0].message.content)
    text = input("Enter prompt: ")
    