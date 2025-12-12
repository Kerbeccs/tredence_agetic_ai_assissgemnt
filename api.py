
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Dict, Any, List, Optional
import uuid

from workflow import cpp_review_agent, create_workflow_from_definition
from engine import StateGraph

app = FastAPI(title="C++ Workflow Engine", version="1.0.0")

graphs_db = {}
runs_db = {}

class GraphCreateRequest(BaseModel):
    name: str
    nodes: Dict[str, str]  
    edges: Dict[str, Any]  
    entry_point: str = "start"

class GraphRunRequest(BaseModel):
    graph_id: Optional[str] = None
    initial_state: Dict[str, Any]

class GraphRunResponse(BaseModel):
    run_id: str
    graph_id: str
    status: str
    message: str

@app.get("/")
async def root():
    return {
        "message": "C++ Workflow Engine API",
        "endpoints": {
            "POST /graph/create": "Create a workflow graph",
            "POST /graph/run": "Run a workflow",
            "GET /graph/state/{run_id}": "Get workflow state"
        },
        "predefined_workflow": "Use graph_id='cpp_review' for C++ code review"
    }

@app.post("/graph/create", response_model=Dict[str, str])
async def create_graph(request: GraphCreateRequest):
    try:
        graph_id = str(uuid.uuid4())[:8]
        
        graphs_db[graph_id] = {
            "id": graph_id,
            "name": request.name,
            "nodes": request.nodes,
            "edges": request.edges,
            "entry_point": request.entry_point
        }
        
        return {"graph_id": graph_id, "status": "created"}
    
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@app.post("/graph/run", response_model=GraphRunResponse)
async def run_graph(request: GraphRunRequest):
    """Run a workflow"""
    try:
        if not request.graph_id or request.graph_id == "cpp_review":
            result = cpp_review_agent.invoke(request.initial_state)
            
            run_id = str(uuid.uuid4())[:8]
            runs_db[run_id] = {
                "run_id": run_id,
                "graph_id": "cpp_review",
                "state": result,
                "status": "completed"
            }
            
            return GraphRunResponse(
                run_id=run_id,
                graph_id="cpp_review",
                status="completed",
                message="Workflow executed successfully"
            )
        
        elif request.graph_id in graphs_db:
            graph_def = graphs_db[request.graph_id]
            
            workflow = create_workflow_from_definition(
                nodes=graph_def["nodes"],
                edges=graph_def["edges"],
                entry_point=graph_def["entry_point"]
            )
            
            result = workflow.invoke(request.initial_state)
            
            run_id = str(uuid.uuid4())[:8]
            runs_db[run_id] = {
                "run_id": run_id,
                "graph_id": request.graph_id,
                "state": result,
                "status": "completed"
            }
            
            return GraphRunResponse(
                run_id=run_id,
                graph_id=request.graph_id,
                status="completed",
                message="Workflow executed successfully"
            )
        
        
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/graph/state/{run_id}")
async def get_state(run_id: str):
    """Get the state of a workflow run"""
    if run_id not in runs_db:
        raise HTTPException(status_code=404, detail="Run not found")
    
    return runs_db[run_id]

@app.get("/graphs")
async def list_graphs():
    """List all available graphs"""
    return {
        "graphs": list(graphs_db.keys()),
        "predefined": ["cpp_review"]
    }