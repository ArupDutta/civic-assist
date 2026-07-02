from langgraph.graph import END
from langgraph.graph import START
from langgraph.graph import StateGraph

from app.graph.nodes import process_message
from app.graph.state import ChatState


builder = StateGraph(ChatState)

builder.add_node(
    "process_message",
    process_message
)

builder.add_edge(
    START,
    "process_message"
)

builder.add_edge(
    "process_message",
    END
)

graph = builder.compile()