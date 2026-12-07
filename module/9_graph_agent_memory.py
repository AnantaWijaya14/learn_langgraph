from langgraph.graph import START, END, StateGraph, MessagesState
from langchain_groq import ChatGroq 
from langchain.tools import tool 
from langgraph.prebuilt import tools_condition, ToolNode 
from langchain.messages import SystemMessage, HumanMessage
from typing import Literal
from langgraph.checkpoint.memory import InMemorySaver
from dotenv import load_dotenv

load_dotenv()

model_llm = ChatGroq(model='openai/gpt-oss-120b')

# tool
@tool 
def multiply(nb1: int, nb2: int)->int:
    """this function about multiply two numbers """
    return nb1*nb2 

@tool 
def addition(nb1: int, nb2: int)->int:
    """this function about sum two numbers """
    return nb1+nb2 

@tool 
def substraction(nb1: int, nb2: int)->int:
    """this function about substraction two numbers """
    return nb1-nb2 

model_llm_with_tools = model_llm.bind_tools([multiply, addition, substraction])

# nodes 
def chat_with_tools(state: MessagesState)->MessagesState:
    return {"messages": [model_llm_with_tools.invoke(state["messages"])]}

# Graph
builder = StateGraph(MessagesState)

builder.add_node("chat_with_tools", chat_with_tools)
builder.add_node("tools", ToolNode([multiply, addition, substraction]))

builder.add_edge(START, "chat_with_tools")
builder.add_conditional_edges('chat_with_tools', tools_condition)
builder.add_edge("tools", END)

memory = InMemorySaver()

graph = builder.compile(checkpointer=memory)

# Specify a thread
config = {"configurable": {"thread_id":"1"}}

# Specify an input
messages= [HumanMessage(content="Add 3 and 4")]

#Run
response = graph.invoke({"messages": messages}, config)
print(response['messages'][-1].content)