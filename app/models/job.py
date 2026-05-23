from sqlalchemy import Column, Integer, String, Text, Boolean, DateTime, Enum, JSON
from sqlalchemy.sql import func
from database.base import Base
import enum


class JobStatus(str, enum.Enum):
    ACTIVE = "active"
    PAUSED = "paused"
    DISABLED = "disabled"


class JobType(str, enum.Enum):
    HTTP_REQUEST = "http_request"
    REPORT_GENERATE = "report_generate"
    DB_CLEANUP = "db_cleanup"
    NOTIFICATION = "notification"
    DATA_SYNC = "data_sync"


class Job(Base):
    __tablename__ = "jobs"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False, unique=True)
    description = Column(Text)
    job_type = Column(Enum(JobType), nullable=False)
    status = Column(Enum(JobStatus), default=JobStatus.ACTIVE)
    cron_expression = Column(String(100))        # e.g. "0 9 * * 1-5"
    interval_seconds = Column(Integer)           # alternative: run every N seconds
    config = Column(JSON, default={})            # job-specific configuration
    last_run_at = Column(DateTime(timezone=True))
    next_run_at = Column(DateTime(timezone=True))
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
