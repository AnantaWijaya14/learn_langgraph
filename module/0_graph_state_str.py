from langgraph.graph import StateGraph, START, END

# nodes
def greeting(state: str)->str:
    """This function greets people to AJ """
    return state + " Welcome to my learning course"

# Edges

# Langgraph putting our graph together
builder = StateGraph(str)

# add nodes to our graph
builder.add_node('greeting', greeting)

# add edge to our graph
builder.add_edge(START, 'greeting')
builder.add_edge('greeting', END)

# graph
graph = builder.compile()

# print(graph.invoke('Hi i am anan!'))

