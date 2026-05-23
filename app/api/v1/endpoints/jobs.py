from fastapi import APIRouter, Depends, HTTPException, status, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from typing import List, Optional
from database.base import get_db
from app.services.job_service import JobService
from app.models.job import JobStatus
from pydantic import BaseModel

router = APIRouter(prefix="/jobs", tags=["jobs"])


class JobCreate(BaseModel):
    name: str
    description: Optional[str] = None
    job_type: str
    cron_expression: Optional[str] = None
    interval_seconds: Optional[int] = None
    config: dict = {}


@router.get("/")
async def list_jobs(status: Optional[str] = None, db: AsyncSession = Depends(get_db)):
    service = JobService(db)
    status_filter = JobStatus(status) if status else None
    return await service.get_all(status=status_filter)


@router.post("/", status_code=status.HTTP_201_CREATED)
async def create_job(data: JobCreate, db: AsyncSession = Depends(get_db)):
    service = JobService(db)
    return await service.create(data.model_dump())


@router.post("/{job_id}/run")
async def trigger_job(job_id: int, background_tasks: BackgroundTasks, db: AsyncSession = Depends(get_db)):
    service = JobService(db)
    job = await service.get_by_id(job_id)
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    # Dispatch to Celery worker
    from worker.tasks import run_http_job
    run_http_job.delay(job.config)
    await service.record_run(job_id)
    return {"message": f"Job '{job.name}' triggered", "job_id": job_id}


@router.patch("/{job_id}/status")
async def update_job_status(job_id: int, new_status: str, db: AsyncSession = Depends(get_db)):
    service = JobService(db)
    job = await service.update_status(job_id, JobStatus(new_status))
    if not job:
        raise HTTPException(status_code=404, detail="Job not found")
    return job


@router.get("/summary")
async def job_summary(db: AsyncSession = Depends(get_db)):
    service = JobService(db)
    return await service.get_summary()
