import os
import time
import asyncio

# Shared Volumes (Must match docker-compose mapping)
# Inside Backend container:
QUEUE_DIR = "/app/simulation-engine/queue" 
OUTPUT_DIR = "/app/experiments"

class Sandbox:
    @staticmethod
    async def run_simulation(code: str, job_id: str) -> str:
        """
        1. Writes code to shared volume.
        2. Waits for Worker to finish.
        3. Returns path to MP4 or raises Error.
        """
        filename = f"{job_id}.py"
        code_path = os.path.join(QUEUE_DIR, filename)
        log_path = os.path.join(OUTPUT_DIR, f"{job_id}.log")
        video_path = os.path.join(OUTPUT_DIR, f"{job_id}.mp4")

        # 1. Write the Code Ticket
        print(f"📨 Dispatching Job {job_id} to Worker...")
        os.makedirs(QUEUE_DIR, exist_ok=True)
        with open(code_path, "w") as f:
            f.write(code)

        # 2. Wait for Result (Polling)
        timeout = 60  # seconds
        start_time = time.time()
        
        while time.time() - start_time < timeout:
            if os.path.exists(log_path):
                # Job finished! Check status.
                with open(log_path, "r") as f:
                    status = f.read()
                
                if "SUCCESS" in status:
                    if os.path.exists(video_path):
                        return video_path
                    else:
                        raise RuntimeError("Worker reported success, but video file is missing.")
                else:
                    raise RuntimeError(f"Simulation Failed: {status}")
            
            await asyncio.sleep(1) # Wait 1s before checking again

        raise TimeoutError("Simulation timed out. Worker is stuck or offline.")
