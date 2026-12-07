from langgraph.graph import StateGraph, START, END
from typing_extensions import TypedDict

# State
class State(TypedDict):
    graph_str: str 


# Node
def gretting(state: State)->State:
    """Function takes a dict and return a dict with greeting """
    return {"graph_str": state["graph_str"] + " Welcome to my course"}

# Edges

# Putting out graph together
builder = StateGraph(State)

builder.add_node('greeting', gretting)
builder.add_edge(START,'greeting')
builder.add_edge('greeting', END)

graph = builder.compile()