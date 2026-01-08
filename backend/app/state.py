from typing import Dict, List, Any
import datetime

# In-memory "Database"
# Structure: { "job_id": { "status": "processing", "logs": [], "result": {}, "video_url": "", "simulation_url": "" } }
jobs_db: Dict[str, Any] = {}

def update_job_log(job_id: str, message: str):
    timestamp = datetime.datetime.now().strftime("%H:%M:%S")
    entry = f"[{timestamp}] {message}"
    if job_id in jobs_db:
        jobs_db[job_id]["logs"].append(entry)
        # print(f"📝 {job_id}: {message}") # Debug print

def update_job_status(job_id: str, status: str, result: Dict = None):
    if job_id in jobs_db:
        jobs_db[job_id]["status"] = status
        if result:
            jobs_db[job_id]["result"] = result
