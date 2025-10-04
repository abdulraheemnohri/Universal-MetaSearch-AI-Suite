from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from core import workflow

router = APIRouter()

class WorkflowRequest(BaseModel):
    query: str
    category: str

@router.post("/workflows/run", status_code=200)
def run_workflow(request: WorkflowRequest):
    """
    API endpoint to trigger the basic OSINT workflow.
    """
    try:
        report_path = workflow.run_basic_workflow(
            query=request.query,
            category=request.category
        )
        if report_path:
            return {"message": "Workflow completed successfully.", "report_path": report_path}
        else:
            return {"message": "Workflow ran, but no results were found to generate a report."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))