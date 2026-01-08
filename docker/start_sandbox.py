from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import subprocess
import os
import uuid
from pathlib import Path
from fastapi.responses import FileResponse

app = FastAPI()

class RenderRequest(BaseModel):
    code: str
    class_name: str

OUTPUT_DIR = Path("/app/output")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

@app.post("/render")
async def render_scene(request: RenderRequest):
    request_id = str(uuid.uuid4())
    file_name = f"scene_{request_id}.py"
    file_path = OUTPUT_DIR / file_name
    
    # Write code to file
    with open(file_path, "w") as f:
        f.write(request.code)
    
    # Output video path (Manim defaults)
    # manim -ql scene.py ClassName
    # Output: media/videos/scene/480p15/ClassName.mp4 (Low Quality for speed)
    
    # We force output filename to be predictable
    output_video_name = f"{request_id}.mp4"
    
    cmd = [
        "manim",
        "-ql",              # Quality: Low (480p, 15fps) - CHANGE TO -qh for production
        "--media_dir", "/app/media", 
        "-o", output_video_name,
        str(file_path),
        request.class_name
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
        
        if result.returncode != 0:
            return {
                "status": "error", 
                "stderr": result.stderr,
                "stdout": result.stdout
            }
            
        # Locate the output file
        # By default manim puts it in media/videos/{file_name_stem}/480p15/{output_video_name}
        # But we specified -o, so it should be exactly where we expect relative to media dir?
        # Actually manim is tricky with paths. Let's find it.
        
        expected_path = Path(f"/app/media/videos/{file_path.stem}/480p15/{output_video_name}")
        
        if expected_path.exists():
            return {
                "status": "success",
                "video_path": str(expected_path),
                "logs": result.stdout
            }
        else:
             return {
                "status": "error",
                "message": "Render finished but video file not found found.",
                "expected_path": str(expected_path),
                "stdout": result.stdout
            }

    except subprocess.TimeoutExpired:
        return {"status": "error", "message": "Render timed out (Limit: 60s)"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@app.get("/video/{video_path:path}")
async def get_video(video_path: str):
    file_path = Path(video_path)
    if not file_path.exists():
        raise HTTPException(status_code=404, detail="Video not found")
    return FileResponse(file_path)
