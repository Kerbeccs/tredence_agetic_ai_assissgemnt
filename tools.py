from typing import Dict, Any

# No @tool decorator needed, just regular functions
# But keeping your style of function definitions

def extract_functions(state: Dict[str, Any]) -> Dict[str, Any]:
    """Extract C++ functions - SIMILAR TO YOUR TOOLS"""
    code = state.get("code", "")
    functions = []
    
    lines = code.split('\n')
    for i, line in enumerate(lines):
        line_clean = line.strip()
        
        # Look for function signatures (your logic)
        if any(line_clean.startswith(rt) for rt in ["void ", "int ", "bool ", "float "]):
            if '(' in line_clean and ')' in line_clean:
                func_name = line_clean.split('(')[0].split()[-1]
                functions.append({
                    "name": func_name,
                    "line": i + 1,
                    "signature": line_clean
                })
    
    return {
        "functions": functions,
        "function_names": [f["name"] for f in functions],
        "function_count": len(functions)
    }

def analyze_complexity(state: Dict[str, Any]) -> Dict[str, Any]:
    """Analyze time complexity - LIKE YOUR TOOLS"""
    code = state.get("code", "")
    
    # Your complexity logic
    has_loops = 'for ' in code or 'while ' in code
    nested_level = 0
    max_nesting = 0
    
    for char in code:
        if char == '{':
            nested_level += 1
            max_nesting = max(max_nesting, nested_level)
        elif char == '}':
            nested_level -= 1
    
    # Determine Big O
    if max_nesting >= 3:
        complexity = "O(n³)"
    elif max_nesting == 2:
        complexity = "O(n²)"
    elif has_loops:
        complexity = "O(n)"
    else:
        complexity = "O(1)"
    
    return {
        "complexity": complexity,
        "max_nesting": max_nesting,
        "has_loops": has_loops
    }

def check_syntax(state: Dict[str, Any]) -> Dict[str, Any]:
    """Check {} and ; - SIMPLE LIKE YOUR TOOLS"""
    code = state.get("code", "")
    errors = []
    
    # Check braces
    if code.count('{') != code.count('}'):
        errors.append("Unbalanced braces")
    
    # Check semicolons after statements
    lines = code.split('\n')
    for i, line in enumerate(lines, 1):
        if 'return ' in line and not line.strip().endswith(';'):
            errors.append(f"Missing semicolon at line {i}")
    
    return {
        "syntax_errors": errors,
        "has_errors": len(errors) > 0
    }

def suggest_improvements(state: Dict[str, Any]) -> Dict[str, Any]:
    """Suggest fixes - LIKE YOUR AGENT LOGIC"""
    issues = []
    
    if state.get("complexity") == "O(n²)":
        issues.append("Consider reducing nested loops")
    
    if state.get("has_errors", False):
        issues.append("Fix syntax errors first")
    
    if state.get("max_nesting", 0) > 2:
        issues.append("Reduce nesting depth")
    
    return {
        "suggestions": issues,
        "quality_score": 10 - len(issues)  # Simple scoring
    }