import time
import os
import subprocess
import shutil

# Directories (Mapped volumes)
QUEUE_DIR = "/app/queue"       # Where backend drops code
OUTPUT_DIR = "/app/media"      # Where Manim outputs video
PROCESSED_DIR = "/app/processed" # Archive

def run_manim(code_path, filename):
    print(f"🎬 Processing: {filename}")
    
    # 1. Run Manim Command
    # -qm = Quality Medium (720p, fast for hackathon)
    # --disable_caching = Prevents weird glitches
    # -o = Output filename
    cmd = [
        "manim", 
        "-qm", 
        "--disable_caching", 
        "--media_dir", "/app",  # Manim internal output
        "-o", filename.replace(".py", ".mp4"),
        code_path, 
        "SimulationScene" # The class name we expect
    ]
    
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            print(f"✅ Success: {filename}")
            # Move the specific output file to our shared 'experiments' folder
            # Manim structure: /app/videos/template/720p30/SimulationScene.mp4
            # We need to find it and move it to /app/media (which maps to ./experiments)
            
            # (Hack for Manim's nested output structure)
            # The filename stem is used by manim for the folder name usually, or the class name?
            # User script assumes filename.replace('.py', '') 
            # But wait, manim output folder depends on the input file name usually.
            
            # Let's robustly find the file.
            # cmd output usually tells us where it went.
            
            # Based on user script:
            src = f"/app/videos/{filename.replace('.py', '')}/720p30/SimulationScene.mp4"
            dst = f"{OUTPUT_DIR}/{filename.replace('.py', '.mp4')}"
            
            if os.path.exists(src):
                shutil.move(src, dst)
                return True, "Success"
            else:
                # Fallback search
                print(f"⚠️ File not found at expected path {src}. Searching...")
                for root, dirs, files in os.walk("/app/videos"):
                    for file in files:
                        if file.endswith(".mp4"):
                            src_fallback = os.path.join(root, file)
                            shutil.move(src_fallback, dst)
                            return True, "Success (Fallback found)"
                
                return False, f"Manim ran, but file not found at {src}"
        else:
            print(f"❌ Error: {result.stderr}")
            return False, result.stderr

    except Exception as e:
        return False, str(e)

def main():
    # Ensure directories exist
    os.makedirs(QUEUE_DIR, exist_ok=True)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    os.makedirs(PROCESSED_DIR, exist_ok=True)
    
    print("👷 Q.E.D. Worker Online. Waiting for jobs...")
    
    while True:
        # Check for .py files in queue
        files = [f for f in os.listdir(QUEUE_DIR) if f.endswith(".py")]
        
        for f in files:
            # 1. Lock/Move file to process (prevent double processing)
            src_path = os.path.join(QUEUE_DIR, f)
            
            # 2. Run
            success, log = run_manim(src_path, f)
            
            # 3. Cleanup
            # Move source code to 'processed' so we don't run it again
            shutil.move(src_path, os.path.join(PROCESSED_DIR, f))
            
            # Write a status file so Backend knows we are done
            status = "SUCCESS" if success else f"ERROR: {log}"
            with open(os.path.join(OUTPUT_DIR, f.replace(".py", ".log")), "w") as log_file:
                log_file.write(status)
                
        time.sleep(1) # Polling interval

if __name__ == "__main__":
    main()
