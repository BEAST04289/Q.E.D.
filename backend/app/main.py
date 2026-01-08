from fastapi import FastAPI, UploadFile, File, HTTPException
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

# Mount 'experiments' to serve generated videos
# Host path './experiments' maps to '/experiments' in URL
# Mount 'backend/temp' to serve uploaded videos
os.makedirs("backend/temp", exist_ok=True)
app.mount("/uploads", StaticFiles(directory="backend/temp"), name="uploads")

# Mount 'experiments' to serve generated videos
# Host path './experiments' maps to '/experiments' in URL
os.makedirs("experiments", exist_ok=True)
app.mount("/experiments", StaticFiles(directory="experiments"), name="experiments")

# ----------------------------------------------------
# 1. ANALYZE (The Eyes + Brain)
# ----------------------------------------------------
@app.post("/analyze")
async def analyze_video(file: UploadFile = File(...)):
    """
    1. Uploads video.
    2. Uses Gemini to identify phenomenon & parameters.
    3. Uses Gemini to predict physics.
    """
    job_id = f"job_{uuid.uuid4().hex[:8]}"
    
    # Save Video Locally
    os.makedirs("backend/temp", exist_ok=True)
    filename = f"{job_id}_{file.filename}"
    temp_path = f"backend/temp/{filename}"
    
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
        
    print(f"received video: {temp_path}")

    # Construct URL for the frontend
    # Assuming backend runs on same host/port, or via proxy. 
    # Frontend will use relative path or full URL if needed.
    # Ideally should be environment variable for BASE_URL, but relative path works if proxying 
    # or absolute path if frontend knows backend URL.
    video_url = f"http://localhost:8000/uploads/{filename}"

    # TODO: Extract a frame for Gemini 
    # For now, we assume Gemini can handle video or we take 1st frame.
    # We will implement frame extraction helper later if needed.
    # Passing the video file path directly to gemini client (which handles upload)
    
    # Note: Gemini 1.5/3 accepts video files. 
    # Our client.analyze_video_frame takes a frame_path.
    # Let's extract a frame using OpenCV for analysis PROMPT.
    import cv2
    cap = cv2.VideoCapture(temp_path)
    ret, frame = cap.read()
    frame_path = f"backend/temp/{job_id}_frame.jpg"
    
    if not ret:
        cap.release()
        print(f"❌ OpenCV failed to read video: {temp_path}")
        raise HTTPException(status_code=400, detail="Could not read video file. Ensure valid format.")
        
    cv2.imwrite(frame_path, frame)
    cap.release()
    
    if not os.path.exists(frame_path):
         raise HTTPException(status_code=500, detail="Frame extraction failed (file not created).")

    # SYSTEM PROMPT for Analysis
    analysis_prompt = """
    Analyze this physics video.
    Return JSON:
    {
        "phenomenon": "pendulum" | "projectile" | "spring",
        "params": {
             "LENGTH": 2.5,
             "GRAVITY": 9.8,
             "INITIAL_ANGLE": 0.2
             ...
        },
        "confidence": 0.85
    }
    """
    
    try:
        # 1. Vision Analysis
        analysis_json = await gemini_client.analyze_video_frame(frame_path, analysis_prompt)
        # Clean markdown
        analysis_data = json.loads(analysis_json.replace("```json", "").replace("```", "").strip())
        
        # 2. Prediction (Deep Think)
        prediction = await reasoning_engine.predict_physics(
            analysis_data.get("phenomenon"), 
            analysis_data.get("params")
        )
        
        return {
            "status": "success",
            "job_id": job_id,
            "video_path": temp_path,
            "video_url": video_url,
            "analysis": analysis_data,
            "prediction": prediction
        }

    except Exception as e:
        print(f"Analysis Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

# ----------------------------------------------------
# 2. SIMULATE (The Hands + Correction Loop)
# ----------------------------------------------------
import pydantic

class SimulationRequest(pydantic.BaseModel):
    job_id: str
    video_path: str 
    phenomenon: str
    params: dict

@app.post("/simulate")
async def run_simulation(req: SimulationRequest):
    """
    Triggers the Reasoning Engine's Newton Loop.
    """
    try:
        # Call the full reasoning loop
        result = await reasoning_engine.analyze_and_refine(
            job_id=req.job_id,
            real_video_path=req.video_path,
            phenomenon=req.phenomenon,
            params=req.params
        )
        
        # Result contains final_video path (internal docker path).
        # We need to convert it to a URL.
        # Docker Path: /app/experiments/xyz.mp4
        # Host Path: ./experiments/xyz.mp4
        # URL: /experiments/xyz.mp4
        
        internal_path = result.get("final_video")
        filename = os.path.basename(internal_path)
        video_url = f"/experiments/{filename}"
        
        result["video_url"] = video_url
        return result
        
    except Exception as e:
        print(f"Simulation Error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"system": "Q.E.D. API", "status": "ready"}
    
@app.get("/health")
async def health():
    return {"status": "healthy"}
