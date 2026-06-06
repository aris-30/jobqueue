from apscheduler.schedulers.background import BackgroundScheduler
from .database import SessionLocal
from .models import Job

def cleanup_completed_jobs():
    db = SessionLocal()
    db.query(Job).filter(Job.status == "completed").delete()
    db.commit()

def start_scheduler():
    scheduler = BackgroundScheduler()
    scheduler.add_job(cleanup_completed_jobs, "interval", minutes=10)
    scheduler.start()
