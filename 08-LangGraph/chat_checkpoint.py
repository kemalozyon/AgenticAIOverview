from typing_extensions import TypedDict
from typing import Annotated
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model
from langgraph.checkpoint.mongodb import MongoDBSaver
import os


DB_URI = "mongodb://admin:admin@localhost:27017"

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


graph_builder = StateGraph(State)

graph_builder.add_node("chat", chat)

# (START) -> "chat" -> "sampleNode" -> (END)
graph_builder.add_edge(START, "chat")
graph_builder.add_edge("chat", END)

graph = graph_builder.compile()

def compile_graph_with_checkpointer(checkpointer):
    return graph_builder.compile(checkpointer=checkpointer)
 
with MongoDBSaver.from_conn_string(DB_URI) as checkpointer:
    graph_with_checkpointer = compile_graph_with_checkpointer(checkpointer)

    config = {
            "configurable": {
                "thread_id": "1"
            }
        }
    
    prompt = input("👉")
    while prompt != "end":
        for chunk in graph_with_checkpointer.stream(
            State({"messages": [prompt]}), 
            config,
            stream_mode="values"
            ):
            chunk["messages"][-1].pretty_print()
        prompt = input("👉")
    



#State = {messages : ["Hey there"]}
#node runs chatbot(state: ["Hey there"])
