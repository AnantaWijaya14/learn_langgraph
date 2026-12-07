from langgraph.graph import START, END, StateGraph
from typing_extensions import TypedDict, Literal

# State
class State(TypedDict):
    graph_str: str 

# Nodes
def node1(state: State)->State:
    """this is node greet our user """
    return {"graph_str": state["graph_str"] + "Welcome to our classes" }

def node2(state: State)->State:
    """this is node greet our user """
    return {"graph_str": state["graph_str"] + "your are in node 2" }

def node3(state: State)->State:
    """this is node greet our user """
    return {"graph_str": state["graph_str"] + "your are in node 3" }

# Edges
def next_step(state: State)-> Literal["node2","node3"]:
    """guide the state/graph to next node"""
    state_str = state["graph_str"]
    array_state_str = state_str.split(" ")

    if array_state_str[0] == "hello":
        return "node2"
    return "node3"

# Putting graph together
builder = StateGraph(State)

builder.add_node("node1", node1)
builder.add_node("node2", node2)
builder.add_node("node3", node3)

builder.add_edge(START, "node1")
builder.add_conditional_edges('node1', next_step)
builder.add_edge('node2', END)
builder.add_edge('node3', END)

graph = builder.compile()
