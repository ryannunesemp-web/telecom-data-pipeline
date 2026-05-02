from src.config import SessionLocal
from src.db.models import PipelineRun, PipelineStep


def create_run(status="RUNNING", version="1.0"):
    session = SessionLocal()

    run = PipelineRun(
        status=status,
        job_version=version
    )

    session.add(run)
    session.commit()
    session.refresh(run)

    session.close()

    return run.id


def create_step(run_id, step_name, status, message):
    session = SessionLocal()

    step = PipelineStep(
        run_id=run_id,
        step_name=step_name,
        status=status,
        message=message
    )

    session.add(step)
    session.commit()
    session.close()