# C++ Workflow Engine

A simplified LangGraph-like workflow engine for C++ code review with FastAPI backend.

## What This Project Does

This is a workflow engine that analyzes C++ code through a series of connected steps (like LangGraph). You can:
1. Create custom workflows with nodes and edges
2. Run code analysis workflows via CLI or API
3. Get C++ code review with complexity analysis and suggestions

## Project Structure

### engine.py
The core workflow engine. It works like LangGraph's StateGraph:
- Creates workflow graphs with nodes and edges
- Handles sequential execution
- Supports conditional branching and looping
- Tracks state between nodes

### state.py
Defines the data structure that flows through the workflow. Contains:
- C++ code input
- Analysis results (complexity, functions found, errors)
- Execution tracking information

### tools.py
Rule-based C++ analysis tools (no AI/ML):
- extract_functions: Finds function definitions in code
- analyze_complexity: Calculates time complexity (O(1), O(n), O(n^2), etc.)
- check_syntax: Validates braces and semicolons
- suggest_improvements: Provides code improvement suggestions

### workflow.py
Builds the C++ code review workflow:
- Creates a graph with analysis nodes
- Sets up the execution flow
- Defines looping conditions for iterative improvement

### api.py
FastAPI backend that exposes the engine as REST API:
- POST /graph/create: Define new workflows
- POST /graph/run: Execute workflows
- GET /graph/state/{id}: Check execution status
- GET /: API documentation

### main.py
Command-line interface:
- Interactive code analysis
- Run workflows from terminal
- Start API server

## How to Run

### Setup
```bash
pip install -r requirements.txt