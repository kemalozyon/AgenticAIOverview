import os
from dotenv import load_dotenv
from typing import Optional, Literal, TypedDict
from langgraph.graph import StateGraph, END, START
from openai import OpenAI
from google import genai
import json

load_dotenv()

gemini_key = os.getenv("GEMINI_KEY")

client = OpenAI()

client_gem = genai.Client(api_key=gemini_key)

class State(TypedDict):
    user_query : str
    llm_output: Optional[str]
    
    is_good: Optional[bool]
    
def chatbot(state: State):
    print("\nChatbot node: ", state)
    response = client.chat.completions.create(
        model="gpt-5-2025-08-07",
        messages=[
            {"role": "user", "content": state.get("user_query")}
        ]
    )
    return {"llm_output" : response.choices[0].message.content}

def evaluate_llm(state: State) -> dict:
    q = state["user_query"]
    a = state.get("llm_output") or ""
    judge_prompt = f"""
Evaluate the assistant answer.

Return ONLY valid JSON with this schema:
{{
  "is_good": boolean,
  "score": integer, 
  "reasons": string
}}

Question: {q}
Answer: {a}
"""
    resp = client.chat.completions.create(
        model="gpt-5-2025-08-07",
        messages=[{"role": "user", "content": judge_prompt}],
        response_format={"type": "json_object"},
    )

    data = json.loads(resp.choices[0].message.content)
    return {
        "is_good": bool(data.get("is_good")),
        # istersen State'e score/reasons da eklersin
        # "score": data.get("score"),
        # "reasons": data.get("reasons"),
    }

    

def evaluate_response(state: State) -> Literal["chatbot_gemini", "endnode"]:
    print("\nEvaluate node: ", state)
    return "endnode" if state.get("is_good") else "chatbot_gemini"

def chatbot_gemini(state: State):
    print("\nChatbot GEMİNİ node: ", state)
    response = client_gem.models.generate_content(
        model="gemini-3-flash-preview", contents=state.get("user_query")
    )
    return {"llm_output":response.text}
    
def endnode(state: State):
    print("\nEnd node: ", state)
    return state

graph_builder = StateGraph(State)
graph_builder.add_node("chatbot",chatbot)
graph_builder.add_node("evaluate_llm", evaluate_llm)
graph_builder.add_node("endnode", endnode)
graph_builder.add_node("chatbot_gemini", chatbot_gemini)


graph_builder.add_edge(START, "chatbot")
graph_builder.add_edge("chatbot", "evaluate_llm")
graph_builder.add_conditional_edges("evaluate_llm", evaluate_response)
graph_builder.add_edge("chatbot_gemini", "endnode")
graph_builder.add_edge("endnode", END)

graph = graph_builder.compile()
updated_state = graph.invoke(State({"user_query": "What is the capital of paris"}))

print("\nUpdated State: ", updated_state)