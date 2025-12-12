"""
Simplified StateGraph implementation similar to LangGraph
"""
from typing import Dict, Any, Callable, List, Optional

class StateGraph:
    """Simple workflow engine like LangGraph's StateGraph"""
    
    def __init__(self, state_schema: Dict[str, Any] = None):
        self.nodes: Dict[str, Callable] = {}
        self.edges: Dict[str, str] = {}
        self.conditional_edges: Dict[str, Dict] = {}
        self.entry_point: Optional[str] = None
        
    def add_node(self, name: str, func: Callable) -> 'StateGraph':
        """Add a node (function) to the graph"""
        self.nodes[name] = func
        return self
    
    def add_edge(self, from_node: str, to_node: str) -> 'StateGraph':
        """Add a directed edge between nodes"""
        self.edges[from_node] = to_node
        return self
    
    def add_conditional_edges(
        self,
        source: str,
        condition_func: Callable,
        path_map: Dict[Any, str]
    ) -> 'StateGraph':
        """Add conditional branching like LangGraph"""
        self.conditional_edges[source] = {
            "condition": condition_func,
            "paths": path_map
        }
        return self
    
    def set_entry_point(self, node: str) -> 'StateGraph':
        """Set the starting node"""
        self.entry_point = node
        return self
    
    def compile(self) -> 'CompiledGraph':
        """Compile the graph for execution"""
        return CompiledGraph(self)

class CompiledGraph:
    """Executable compiled graph"""
    
    def __init__(self, graph: StateGraph):
        self.graph = graph
    
    def invoke(self, initial_state: Dict[str, Any]) -> Dict[str, Any]:
        """Execute the workflow once"""
        state = initial_state.copy()
        current = self.graph.entry_point
        execution_log = []
        
        while current and current != "END":
            # Execute current node
            if current in self.graph.nodes:
                result = self.graph.nodes[current](state)
                state.update(result)
                state["current_node"] = current
                
                # Log execution
                execution_log.append({
                    "node": current,
                    "result": result,
                    "state_snapshot": state.copy()
                })
            
            # Determine next node
            next_node = None
            
            if current in self.graph.conditional_edges:
                # Handle conditional edges
                cond_info = self.graph.conditional_edges[current]
                condition_result = cond_info["condition"](state)
                next_node = cond_info["paths"].get(condition_result, "END")
            elif current in self.graph.edges:
                # Simple edge
                next_node = self.graph.edges[current]
            
            current = next_node
        
        state["execution_log"] = execution_log
        state["status"] = "completed"
        return state
    
    def stream(self, initial_state: Dict[str, Any]):
        """Stream execution step by step"""
        state = initial_state.copy()
        current = self.graph.entry_point
        
        while current and current != "END":
            # Yield current state
            yield {"current_node": current, "state": state.copy()}
            
            # Execute node
            if current in self.graph.nodes:
                result = self.graph.nodes[current](state)
                state.update(result)
            
            # Determine next
            if current in self.graph.conditional_edges:
                cond_info = self.graph.conditional_edges[current]
                condition_result = cond_info["condition"](state)
                current = cond_info["paths"].get(condition_result, "END")
            elif current in self.graph.edges:
                current = self.graph.edges[current]
            else:
                current = "END"
        
        yield {"current_node": "END", "state": state}