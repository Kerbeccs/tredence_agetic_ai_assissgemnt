import json
import sys
from workflow import cpp_review_agent

def run_cli():
    print("\n" + "="*50)
    print("C++ Code Review Workflow Engine")
    print("="*50)
    
    print("\nEnter your C++ code (type 'END' on new line to finish):")
    
    code_lines = []
    while True:
        line = input()
        if line.strip().upper() == "END":
            break
        code_lines.append(line)
    
    if not code_lines:
        print("\nNo code provided.")
        return
    
    code = "\n".join(code_lines)
    
    print("\nEnter complexity threshold (O(1), O(n), O(n²)):")
    threshold = input().strip() or "O(n)"
    
    print("\n" + "="*50)
    print("Analyzing code...")
    print("="*50)
    
    initial_state = {
        "code": code,
        "threshold": threshold,
        "quality_score": 0,
        "iterations": 0,
        "execution_log": [],
        "status": "running"
    }
    
    result = cpp_review_agent.invoke(initial_state)
    
    print("\n" + "="*50)
    print("RESULTS")
    print("="*50)
    
    print(f"\nComplexity: {result.get('complexity', 'Unknown')}")
    print(f"Quality Score: {result.get('quality_score', 0)}/10")
    print(f"Iterations: {result.get('iterations', 0)}")
    
    functions = result.get('functions', [])
    if functions:
        print(f"\nFunctions Found ({len(functions)}):")
        for func in functions[:5]:
            print(f"  {func.get('name')} (line {func.get('line')})")
    
    errors = result.get('syntax_errors', [])
    if errors:
        print(f"\nSyntax Errors ({len(errors)}):")
        for error in errors:
            print(f"  {error}")
    else:
        print("\nNo syntax errors found")
    
    suggestions = result.get('suggestions', [])
    if suggestions:
        print(f"\nSuggestions ({len(suggestions)}):")
        for i, suggestion in enumerate(suggestions, 1):
            print(f"  {i}. {suggestion}")
    
    if result.get('has_recursion', False):
        print(f"\nRecursion detected: {result.get('recursive_functions', [])}")
    
    print("\n" + "="*50)
    print(f"Status: {result.get('status', 'completed')}")
    print("="*50)
    
    print("\nSave results to file? (y/n):")
    if input().lower() == 'y':
        filename = f"code_review_{result.get('quality_score', 0)}.json"
        with open(filename, 'w') as f:
            json.dump(result, f, indent=2)
        print(f"Saved to {filename}")

def run_api():
    import uvicorn
    print("\nStarting FastAPI server: http://localhost:8000")
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)

if __name__ == "__main__":
    if len(sys.argv) > 1:
        if sys.argv[1] == "api":
            run_api()
        elif sys.argv[1] == "help":
            print("Commands:")
            print("  python main.py        - CLI mode")
            print("  python main.py api    - API mode")
            print("  python main.py help   - This help")
        else:
            print(f"Unknown: {sys.argv[1]}")
            print("Use: python main.py help")
    else:
        run_cli()