import time
from .database import SessionLocal
from .models import Job

def process_job(job: Job):
    # Fake heavy computation
    time.sleep(2)
    return f"Processed: {job.input_data}"

def worker_loop():
    db = SessionLocal()
    while True:
        job = db.query(Job).filter(Job.status == "queued").first()
        if job:
            job.status = "processing"
            db.commit()

            result = process_job(job)
            job.result = result
            job.status = "completed"
            db.commit()
        time.sleep(1)
