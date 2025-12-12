"""
Build the C++ code review workflow graph
"""
from engine import StateGraph
from tools import extract_functions, analyze_complexity, check_syntax, suggest_improvements

def create_cpp_review_workflow():
    """Create and return a compiled workflow for C++ code review"""
    
    # Condition function for looping
    def should_continue(state):
        """Determine if we need another iteration"""
        quality = state.get("quality_score", 0)
        iterations = state.get("iterations", 0)
        
        if quality >= 8:  # Good enough
            return "end"
        elif iterations >= 3:  # Max 3 iterations
            return "end"
        else:
            return "continue"
    
    # Build the graph
    graph = StateGraph()
    
    # Add all nodes
    graph.add_node("extract", extract_functions)
    graph.add_node("analyze", analyze_complexity)
    graph.add_node("check", check_syntax)
    graph.add_node("suggest", suggest_improvements)
    
    # Set entry point
    graph.set_entry_point("extract")
    
    # Add edges
    graph.add_edge("extract", "analyze")
    graph.add_edge("analyze", "check")
    graph.add_edge("check", "suggest")
    
    # Add conditional edge for looping
    graph.add_conditional_edges(
        "suggest",
        should_continue,
        {
            "continue": "extract",  # Loop back
            "end": "END"
        }
    )
    
    # Compile and return
    return graph.compile()

# Create global instance
cpp_review_agent = create_cpp_review_workflow()

# Also export a function to create workflows dynamically
def create_workflow_from_definition(nodes, edges, entry_point="start"):
    """Create workflow from API definition"""
    graph = StateGraph()
    
    # This would map node names to actual functions
    # For simplicity, we'll use our predefined tools
    available_tools = {
        "extract_functions": extract_functions,
        "analyze_complexity": analyze_complexity,
        "check_syntax": check_syntax,
        "suggest_improvements": suggest_improvements
    }
    
    # Add nodes
    for node_name, tool_name in nodes.items():
        if tool_name in available_tools:
            graph.add_node(node_name, available_tools[tool_name])
    
    # Set entry point
    graph.set_entry_point(entry_point)
    
    # Add edges
    for from_node, to_node in edges.items():
        if isinstance(to_node, list):
            # Handle branching - for simplicity, take first
            graph.add_edge(from_node, to_node[0])
        else:
            graph.add_edge(from_node, to_node)
    
    return graph.compile()