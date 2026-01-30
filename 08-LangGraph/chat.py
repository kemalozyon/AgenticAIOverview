from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model
import os


llm = init_chat_model(
    model="gpt-4.1-mini",
    model_provider="openai"
)

class State(TypedDict):
    messages: Annotated[list, add_messages]

def chat(state: State):
    response = llm.invoke(state.get("messages"))
    print("\nInside chat node", response,"\n")
    return {"messages": [response]}

def sampleNode(state: State):
    print("\nInside sampleNode node", state, "\n")
    return {"messages": ["Sample message appended"]}

graph_builder = StateGraph(State)

graph_builder.add_node("chat", chat)
graph_builder.add_node("sampleNode", sampleNode)

# (START) -> "chat" -> "sampleNode" -> (END)
graph_builder.add_edge(START, "chat")
graph_builder.add_edge("chat", "sampleNode")
graph_builder.add_edge("sampleNode", END)

graph = graph_builder.compile()

updated_state = graph.invoke(State({"messages": ["Hi"]}))
print("updated_state", updated_state)



#State = {messages : ["Hey there"]}
#node runs chatbot(state: ["Hey there"])
