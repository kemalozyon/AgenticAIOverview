from dotenv import load_dotenv
from openai import OpenAI
import json
from main import get_weather, run_command
from pydantic import BaseModel, Field
from typing import Optional, Literal, Dict, Any

available_tools = {"get_weather": get_weather, "run_command": run_command}

load_dotenv()
client = OpenAI()

SYSTEM_PROMPT = """
You are an expert AI assistant that solves user queries step-by-step.

Return ONLY a JSON object with this schema:
{
  "step": "START" | "PLAN" | "TOOL" | "OBSERVE" | "OUTPUT",
  "content": "string",
  "tool": "get_weather" | "run_command" | null,
  "input": {"city": "string"} | {"command": "string"} | null,
  "output": "string" | null
}

Rules:
- Produce one step per message.
- Use PLAN for reasoning.
- Use TOOL when you need to call an available tool.
- After a TOOL call, you will receive an OBSERVE step.

Available tools:
- get_weather(city: str) -> str
- run_command(command: str) -> str
"""

class ToolInput(BaseModel):
    city: str

class MyOutputFormat(BaseModel):
    step: Literal["START", "PLAN", "TOOL", "OBSERVE", "OUTPUT"]
    content: Optional[str] = None
    tool: Optional[Literal["get_weather", "run_command"]] = None
    input: Optional[ToolInput] = None
    output: Optional[str] = None

message_history = [{"role": "system", "content": SYSTEM_PROMPT}]
while True:
    user_query = input("→ ")
    message_history.append({"role": "user", "content": user_query})

    while True:
        response = client.chat.completions.parse(
            model="gpt-4o",
            response_format=MyOutputFormat,
            messages=message_history
        )

        msg = response.choices[0].message
        parsed: MyOutputFormat = msg.parsed

        # keep the raw JSON in the history
        message_history.append({"role": "assistant", "content": msg.content})

        if parsed.step == "START":
            print("🔥Starting here:", parsed.content)
            continue

        if parsed.step == "PLAN":
            print("🧠Planning:", parsed.content)
            continue

        if parsed.step == "TOOL":
            tool_name = parsed.tool
            if tool_name is None:
                raise ValueError("TOOL step missing 'tool'")

            if parsed.input is None:
                raise ValueError("TOOL step missing 'input'")

            city = parsed.input.city
            tool_output = available_tools[tool_name](city)
            print(f"🛠️ {tool_name}({city}) -> {tool_output}")

            # Provide OBSERVE as an assistant message (DIY tool routing)
            observe_payload = {
                "step": "OBSERVE",
                "content": "Tool call completed.",
                "tool": tool_name,
                "input": {"city": city},
                "output": tool_output
            }
            message_history.append({"role": "assistant", "content": json.dumps(observe_payload)})
            continue

        if parsed.step == "OUTPUT":
            print("😀Result:", parsed.content)
            break

        if parsed.step == "OBSERVE":
            # Typically the model shouldn't emit OBSERVE itself; your code appends it.
            # But handle defensively.
            continue
