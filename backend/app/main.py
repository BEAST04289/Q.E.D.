from fastapi import FastAPI, UploadFile, File, HTTPException, BackgroundTasks
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from dotenv import load_dotenv
import shutil
import os
import uuid
import json

# Services
from app.gemini.client import gemini_client
from app.services.reasoning import reasoning_engine
from app.services.sandbox import Sandbox
from app.state import jobs_db, update_job_log, update_job_status
import datetime

load_dotenv()

app = FastAPI(
    title="Q.E.D. API", 
    description="Backend for Project Q.E.D. - The Autonomous Computational Scientist",
    version="1.0.0"
)

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount paths
os.makedirs("backend/temp", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="backend/temp"), name="uploads")

os.makedirs("experiments", exist_ok=True)
app.mount("/experiments", StaticFiles(directory="experiments"), name="experiments")

# ----------------------------------------------------
# Job Polling (Source of Truth)
# ----------------------------------------------------
@app.get("/jobs/{job_id}")
async def get_job_status(job_id: str):
    """
    The Heartbeat: Frontend polls this to update the UI.
    """
    if job_id not in jobs_db:
        raise HTTPException(status_code=404, detail="Job not found")
    return jobs_db[job_id]

@app.get("/simulation/{filename}")
async def get_simulation_video(filename: str):
    file_path = f"experiments/{filename}"
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Simulation not ready")
    return FileResponse(file_path)

# ----------------------------------------------------
# 1. ANALYZE (Background Process)
# ----------------------------------------------------
async def process_video_task(job_id: str, temp_path: str, video_url: str):
    """
    Background Task: Runs full analysis without blocking response.
    """
    try:
        update_job_status(job_id, "analyzing")
        update_job_log(job_id, "🧠 Gemini 3 Vision: Scanning video frames...")

        # Extract Frame
        import cv2
        cap = cv2.VideoCapture(temp_path)
        ret, frame = cap.read()
        cap.release()
        
        frame_path = f"backend/temp/{job_id}_frame.jpg"
        if ret:
            cv2.imwrite(frame_path, frame)
        else:
            update_job_log(job_id, "❌ Error: Could not read video frame.")
            update_job_status(job_id, "failed")
            return

        # SYSTEM PROMPT for Analysis
        analysis_prompt = """
        Analyze this physics video.
        Return JSON:
        {
            "phenomenon": "pendulum" | "projectile" | "spring",
            "params": { "LENGTH": 2.5, "GRAVITY": 9.8, "INITIAL_ANGLE": 0.2 },
            "confidence": 0.85
        }
        """
        
        # 1. Vision Analysis
        analysis_json = await gemini_client.analyze_video_frame(frame_path, analysis_prompt)
        # Clean markdown
        analysis_data = json.loads(analysis_json.replace("```json", "").replace("```", "").strip())
        
        update_job_log(job_id, f"✅ Detected: {analysis_data.get('phenomenon').upper()}")
        update_job_log(job_id, f"📊 Parameters extracted: {analysis_data.get('params')}")
        
        # 2. Prediction (Deep Think)
        update_job_status(job_id, "thinking")
        update_job_log(job_id, "🤔 Q.E.D. Deep Think: Deriving governing equations...")
        
        prediction = await reasoning_engine.predict_physics(
            analysis_data.get("phenomenon"), 
            analysis_data.get("params")
        )
        
        update_job_log(job_id, f"📐 Equation: {prediction.get('formula_latex')}")
        
        # 3. Store Intermediate Result (so frontend can show physics)
        jobs_db[job_id]["physics"] = {
            "equation": prediction.get('formula_latex'),
            "parameters": analysis_data.get("params")
        }
        
        # 4. Simulation (Newton Loop)
        update_job_status(job_id, "simulating")
        update_job_log(job_id, "💻 Simulation Engine: Generating Python/Manim code...")
        
        result = await reasoning_engine.analyze_and_refine(
            job_id=job_id,
            real_video_path=temp_path,
            phenomenon=analysis_data.get("phenomenon"),
            params=analysis_data.get("params")
        )
        
        # 5. Success
        video_filename = os.path.basename(result.get("final_video"))
        simulation_url = f"http://localhost:8000/simulation/{video_filename}"
        
        jobs_db[job_id]["simulation_url"] = simulation_url
        update_job_log(job_id, "✨ Analysis Complete. Simulation Ready.")
        update_job_status(job_id, "complete")

    except Exception as e:
        print(f"Background Task Error: {e}")
        update_job_log(job_id, f"❌ Error: {str(e)}")
        update_job_status(job_id, "failed")


@app.post("/analyze")
async def analyze_video(background_tasks: BackgroundTasks, file: UploadFile = File(...)):
    """
    Starts the analysis job asynchronously.
    Returns job_id immediately.
    """
    job_id = str(uuid.uuid4())
    
    # Save Video Locally
    os.makedirs("backend/temp", exist_ok=True)
    filename = f"{job_id}_{file.filename}"
    temp_path = f"backend/temp/{filename}"
    
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    print(f"received video: {temp_path}")
    video_url = f"http://localhost:8000/uploads/{filename}"

    # Initialize DB Entry
    jobs_db[job_id] = {
        "status": "queued",
        "logs": ["Video upload received. Queuing for Cortex..."],
        "video_url": video_url,
        "created_at": str(datetime.datetime.now())
    }
    
    # Add to background tasks
    background_tasks.add_task(process_video_task, job_id, temp_path, video_url)
    
    return {"status": "accepted", "job_id": job_id, "video_url": video_url}

@app.get("/")
async def root():
    return {"system": "Q.E.D. API", "status": "ready"}
    
@app.get("/health")
async def health():
    return {"status": "healthy"}
