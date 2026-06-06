from fastapi import FastAPI
from .database import Base, engine, SessionLocal
from .models import Job
from .worker import worker_loop
from .scheduler import start_scheduler
import threading

app = FastAPI()

Base.metadata.create_all(bind=engine)

# Start worker thread
threading.Thread(target=worker_loop, daemon=True).start()

# Start scheduler
start_scheduler()

@app.post("/tasks/submit")
def submit_task(data: str):
    db = SessionLocal()
    job = Job(input_data=data)
    db.add(job)
    db.commit()
    db.refresh(job)
    return {"job_id": job.id}

@app.get("/tasks/status/{job_id}")
def get_status(job_id: int):
    db = SessionLocal()
    job = db.query(Job).filter(Job.id == job_id).first()
    return {"status": job.status}

@app.get("/tasks/result/{job_id}")
def get_result(job_id: int):
    db = SessionLocal()
    job = db.query(Job).filter(Job.id == job_id).first()
    return {"result": job.result}
