from langgraph.graph import START, END, StateGraph
from typing import List, Annotated
from typing_extensions import TypedDict
from langchain_groq import ChatGroq
from langchain_core.messages import AnyMessage
from langgraph.graph import add_messages
from dotenv import load_dotenv
load_dotenv()



# state
class MessageState(TypedDict):
    messages: Annotated[List[AnyMessage], add_messages]


model_llm = ChatGroq(model='openai/gpt-oss-120b')

# node
def chating(state: MessageState)->MessageState:
    return {"messages": [model_llm.invoke(state["messages"])]}

# edge

# graph
builder = StateGraph(MessageState)

builder.add_node("chating", chating)

builder.add_edge(START,'chating')
builder.add_edge('chating', END)

graph = builder.compile()