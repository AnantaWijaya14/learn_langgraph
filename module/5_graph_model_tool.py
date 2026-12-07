from langgraph.graph import START, END, StateGraph, MessagesState
from langchain_groq import ChatGroq
from langchain.tools import tool
from dotenv import load_dotenv

load_dotenv()

model_llm = ChatGroq(model="openai/gpt-oss-120b")

@tool 
def multiply(nb1: int, nb2:int)->int:
    """This tool used for multiplying 2 numbers and returning the product """
    return nb1*nb2 

model_llm_with_tool = model_llm.bind_tools([multiply])

# nodes 
def chat_with_tool(state: MessagesState)->MessagesState:
    return {"messages":[model_llm_with_tool.invoke(state["messages"])]}

# graph
builder = StateGraph(MessagesState)
builder.add_node('chat_with_tool', chat_with_tool)
builder.add_edge(START, 'chat_with_tool')
builder.add_edge('chat_with_tool', END)

graph = builder.compile()