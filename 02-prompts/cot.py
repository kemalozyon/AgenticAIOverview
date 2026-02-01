from dotenv import load_dotenv
from openai import OpenAI
import json

load_dotenv()

client = OpenAI()
SYSTEM_PROMPT = """
    You are an expert AI assistant in resolving user queries using chain of thought.
    You work on START, PLAN, OUTPUT steps.
    You need to first PLAN what needs to be done. The PLAN can be multiple steps.
    Once you think enough PLAN has been done, finally you can give an OUTPUT.

    Rules:
    - Strictly Follow the given JSON output format
    - Only run one step at a time.
    - The sequence of steps is START (where user gives an input), PLAN (That can be multiple times) and finally OUTPUT (which is going to the displayed to the user).

    Output JSON Format:
    {"step" : "START" | "PLAN" | "OUTPUT", "content": "string"}

    Example:
    START: Hey, Can you solve 2 + 3 * 5 / 10

    PLAN: { "step": "PLAN": "content": "Seems like user is interested in math problem" }

    PLAN: { "step": "PLAN": "content": "looking at the problem, we should solve this using BODMAS method" }

    PLAN: { "step": "PLAN": "content": "Yes, The BODMAS is correct thing to be done here" }

    PLAN: { "step": "PLAN": "content": "first we must multiply 3 * 5 which is 15" }

    PLAN: { "step": "PLAN": "content": "Now the new equation is 2 + 15 / 10" }

    PLAN: { "step": "PLAN": "content": "We must perform divide that is 15 / 10 = 1.5" }
    
    PLAN: { "step": "PLAN": "content": "Now the new equation is 2 + 1.5" }
    
    PLAN: { "step": "PLAN": "content": "Now finally lets perform the add 3.5" }
    
    PLAN: { "step": "PLAN": "content": "Great, we have solved and finally left with 3.5 as ans" }
    
    OUTPUT: { "step": "OUTPUT": "content": "3.5 " }
    

"""
message_history = [
    {"role":"system", "content": SYSTEM_PROMPT},
]

user_query = input("Enter your prompt (\"end\" to exit)👉 ")
message_history.append({"role": "user", "content": user_query})
while user_query != "end":
    while True:
        response = client.chat.completions.create(
            model="gpt-4o",
            response_format={"type": "json_object"},
            messages=message_history
        )
        raw_result = (response.choices[0].message.content)
        message_history.append({"role": "user", "content": raw_result})
        parsed_result = json.loads(raw_result)
        
        if parsed_result.get("step") == "START":
            print("🔥Starting here: ", parsed_result.get("content"))
            continue
        elif parsed_result.get("step") == "PLAN":
            print("🧠Planning: ", parsed_result.get("content"))
            continue
        else:
            print("😀Result: ", parsed_result.get("content"))
            break
    user_query = input("Enter your prompt (\"end\" to exit)👉 ")
    message_history.append({"role": "user", "content": user_query})


response = client.chat.completions.create(
    model="gpt-4o",
    response_format={"type": "json_object"},
    messages=[
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": "Hey, write a code to add n numbers in js"},
        # Manually keep adding messages to the history
        {"role": "assistant", "content": json.dumps({"step": "START", "content": "User requested to create JavaScript code to add n numbers."})},
        {"role": "assistant", "content": json.dumps({"step": "PLAN", "content": "To add n numbers, we need to declare a function that takes an array of numbers as input."})},
        {"role": "assistant", "content": json.dumps({"step": "PLAN", "content": "Inside the function, we can use a loop or the reduce method to sum up all the numbers in the array."})},
        {"role": "assistant", "content": json.dumps({"step": "PLAN", "content": "Using the reduce method would be an efficient approach to sum up the numbers as it accumulates the value using a single line of code."})},
        {"role": "assistant", "content": json.dumps({"step": "PLAN", "content": "We can implement this function as `function sumArray(numbers) { return numbers.reduce((accumulator, currentValue) => accumulator + currentValue, 0); }`."})},
        {"role": "assistant", "content": json.dumps({"step": "PLAN", "content": "Using the reduce method would be an efficient approach to sum up the numbers as it accumulates the value using a single line of code."})},
        {"role": "assistant", "content": json.dumps({"step": "PLAN", "content": "Using the reduce method would be an efficient approach to sum up the numbers as it accumulates the value using a single line of code."})},
        {"role": "assistant", "content": json.dumps({"step": "PLAN", "content": "We can implement this function as `function sumArray(numbers) { return numbers.reduce((accumulator, currentValue) => accumulator + currentValue, 0); }`."})}
    ]
)

print(response.choices[0].message.content)