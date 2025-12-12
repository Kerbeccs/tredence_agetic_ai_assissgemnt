"""
State definitions for the workflow
"""
from typing import TypedDict, List, Dict, Any, Optional

class WorkflowState(TypedDict):
    """State that flows through workflow nodes"""
    # Input
    code: str
    threshold: str 
    
    # Extracted data
    functions: List[Dict[str, Any]]
    function_names: List[str]
    recursive_functions: List[str]
    
    # Analysis results
    syntax_errors: List[str]
    complexity: str
    suggestions: List[str]
    quality_score: int
    
    # Execution tracking
    iterations: int
    current_node: str
    execution_log: List[Dict[str, Any]]
    status: str