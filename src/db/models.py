from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

Base = declarative_base()


class PipelineRun(Base):
    __tablename__ = "pipeline_run"

    id = Column(Integer, primary_key=True)
    status = Column(String)
    job_version = Column(String)
    run_date = Column(DateTime, default=datetime.utcnow)


class PipelineStep(Base):
    __tablename__ = "pipeline_step"

    id = Column(Integer, primary_key=True)
    run_id = Column(Integer)
    step_name = Column(String)
    status = Column(String)
    message = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)