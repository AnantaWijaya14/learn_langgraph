from langgraph.graph import START, END, StateGraph, MessagesState
from langchain_groq import ChatGroq
from langchain.tools import tool 
from langgraph.prebuilt import ToolNode, tools_condition
from dotenv import load_dotenv
from langchain.messages import SystemMessage
from typing import Literal

load_dotenv()

model_llm = ChatGroq(model='openai/gpt-oss-120b')

@tool 
def multiply(nb1:int, nb2:int)->int:
    """this function return multiply 2 number """
    return nb1*nb2

@tool 
def addition(nb1:int, nb2:int)->int:
    """this function return sum 2 number """
    return nb1+nb2

@tool 
def substraction(nb1:int, nb2:int)->int:
    """this function return substraction 2 number """
    return nb1-nb2

model_llm_with_tool = model_llm.bind_tools([multiply, addition, substraction])

system_message = SystemMessage("You are helpful techaer and expert in math")

#nodes
def chat_with_tools(state: MessagesState)->MessagesState:
    return {"messages":[model_llm_with_tool.invoke(state["messages"] + system_message)]}

# Graph
builder = StateGraph(MessagesState)

builder.add_node("chat_with_tools", chat_with_tools)
builder.add_node("tools", ToolNode([multiply, addition, substraction]))

builder.add_edge(START, "chat_with_tools")
builder.add_conditional_edges('chat_with_tools', tools_condition)
builder.add_edge('tools', END)

graph = builder.compile()