from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select, func
from app.models.job import Job, JobStatus
from typing import List, Optional
from datetime import datetime


class JobService:
    def __init__(self, db: AsyncSession):
        self.db = db

    async def get_all(self, status: Optional[JobStatus] = None) -> List[Job]:
        query = select(Job).order_by(Job.name)
        if status:
            query = query.where(Job.status == status)
        result = await self.db.execute(query)
        return result.scalars().all()

    async def get_by_id(self, job_id: int) -> Optional[Job]:
        result = await self.db.execute(select(Job).where(Job.id == job_id))
        return result.scalar_one_or_none()

    async def create(self, data: dict) -> Job:
        job = Job(**data)
        self.db.add(job)
        await self.db.commit()
        await self.db.refresh(job)
        return job

    async def update_status(self, job_id: int, status: JobStatus) -> Optional[Job]:
        job = await self.get_by_id(job_id)
        if not job:
            return None
        job.status = status
        await self.db.commit()
        await self.db.refresh(job)
        return job

    async def record_run(self, job_id: int):
        job = await self.get_by_id(job_id)
        if job:
            job.last_run_at = datetime.utcnow()
            await self.db.commit()

    async def get_summary(self) -> dict:
        total = await self.db.scalar(select(func.count(Job.id)))
        active = await self.db.scalar(select(func.count(Job.id)).where(Job.status == JobStatus.ACTIVE))
        return {"total": total, "active": active, "paused": total - active}
