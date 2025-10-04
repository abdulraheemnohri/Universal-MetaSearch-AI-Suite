from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import List
from core import scheduler

router = APIRouter()

class ScheduleRequest(BaseModel):
    job_id: str
    query: str
    category: str
    cron: str

class Job(BaseModel):
    id: str
    name: str
    trigger: str
    next_run_time: str

@router.post("/scheduler/jobs", status_code=201)
def create_job(request: ScheduleRequest):
    """API endpoint to schedule a new search job."""
    try:
        scheduler.schedule_search_job(
            job_id=request.job_id,
            query=request.query,
            category=request.category,
            cron=request.cron
        )
        return {"message": f"Job '{request.job_id}' scheduled successfully."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.get("/scheduler/jobs", response_model=List[Job])
def list_jobs():
    """API endpoint to list all scheduled jobs."""
    try:
        return scheduler.get_scheduled_jobs()
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@router.delete("/scheduler/jobs/{job_id}", status_code=200)
def delete_job(job_id: str):
    """API endpoint to delete a scheduled job."""
    try:
        scheduler.delete_scheduled_job(job_id)
        return {"message": f"Job '{job_id}' deleted successfully."}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))