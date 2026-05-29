from typing import TypedDict
from langgraph.graph import StateGraph, END
from app.services.retriever import retriever
from app.prompts.support_prompt import prompt
from app.services.llm import llm
from app.services.escalation import should_escalate

class GraphState(TypedDict):
    question: str
    context: str
    response: str

def retrieve(state):
    docs = retriever.invoke(state["question"])
    context = "\n".join([
        doc.page_content for doc in docs
    ])
    return {
        "context": context
    }

def generate(state):
    chain = prompt | llm
    response = chain.invoke({
        "context": state["context"],
        "question": state["question"]
    })
    return {
        "response": response.content
    }

def route(state):
    if should_escalate(state["response"]):
        return "escalate"
    return "answer"

def escalate(state):
    print("\nHUMAN AGENT REQUIRED\n")
    human_response = input("Enter response: ")
    return {
        "response": human_response
    }

builder = StateGraph(GraphState)

builder.add_node("retrieve", retrieve)
builder.add_node("generate", generate)
builder.add_node("escalate", escalate)
builder.set_entry_point("retrieve")
builder.add_edge("retrieve", "generate")
builder.add_conditional_edges(
    "generate",
    route,
    {
        "answer": END,
        "escalate": "escalate"
    }
)

builder.add_edge("escalate", END)
graph = builder.compile()
