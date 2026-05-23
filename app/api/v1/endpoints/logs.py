from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from database.base import get_db
from app.models.log import JobLog

router = APIRouter(prefix="/logs", tags=["logs"])


@router.get("/")
async def list_logs(limit: int = 50, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(JobLog).order_by(JobLog.started_at.desc()).limit(limit)
    )
    return result.scalars().all()


@router.get("/{job_id}")
async def logs_for_job(job_id: int, limit: int = 20, db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(JobLog)
        .where(JobLog.job_id == job_id)
        .order_by(JobLog.started_at.desc())
        .limit(limit)
    )
    return result.scalars().all()
