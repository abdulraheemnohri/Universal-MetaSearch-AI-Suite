from apscheduler.schedulers.background import BackgroundScheduler
from apscheduler.jobstores.sqlalchemy import SQLAlchemyJobStore
from core import search_manager
import os

# Define the path for the scheduler's database
db_path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "database", "scheduler.db")
jobstores = {
    'default': SQLAlchemyJobStore(url=f'sqlite:///{db_path}')
}

# Initialize the scheduler
scheduler = BackgroundScheduler(jobstores=jobstores)

def schedule_search_job(job_id: str, query: str, category: str, cron: str):
    """
    Adds a new search job to the scheduler.

    :param job_id: A unique ID for the job.
    :param query: The search query.
    :param category: The search category.
    :param cron: The cron expression for the schedule (e.g., '0 9 * * 1' for every Monday at 9 AM).
    """
    # Use scheduler.add_job to schedule the task
    # The task to run is search_manager.run_search
    scheduler.add_job(
        search_manager.run_search,
        'cron',
        id=job_id,
        args=[query, category],
        replace_existing=True,
        hour=cron.split(' ')[1],
        minute=cron.split(' ')[0],
        day_of_week=cron.split(' ')[4] if len(cron.split(' ')) > 4 else '*',
        day=cron.split(' ')[2] if len(cron.split(' ')) > 2 else '*',
        month=cron.split(' ')[3] if len(cron.split(' ')) > 3 else '*'
    )
    print(f"Job '{job_id}' scheduled for query '{query}' in category '{category}' with cron '{cron}'")

def get_scheduled_jobs():
    """Returns a list of all scheduled jobs."""
    jobs = []
    for job in scheduler.get_jobs():
        jobs.append({
            "id": job.id,
            "name": job.name,
            "trigger": str(job.trigger),
            "next_run_time": str(job.next_run_time)
        })
    return jobs

def delete_scheduled_job(job_id: str):
    """Removes a job from the scheduler."""
    scheduler.remove_job(job_id)
    print(f"Job '{job_id}' has been removed.")

def start_scheduler():
    """Starts the background scheduler."""
    if not scheduler.running:
        scheduler.start()
        print("Scheduler started.")

def shutdown_scheduler():
    """Shuts down the scheduler."""
    if scheduler.running:
        scheduler.shutdown()
        print("Scheduler shut down.")