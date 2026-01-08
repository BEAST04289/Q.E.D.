import time
import os
import subprocess
import shutil

# Directories (Relative to this script)
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

if os.getenv("IS_DOCKER"):
    QUEUE_DIR = "/app/queue"
    OUTPUT_DIR = "/app/media" 
    PROCESSED_DIR = "/app/processed"
    MEDIA_ROOT = "/app"
else:
    QUEUE_DIR = os.path.join(BASE_DIR, "queue")
    OUTPUT_DIR = os.path.join(BASE_DIR, "../experiments") # Output to project experiments folder
    PROCESSED_DIR = os.path.join(BASE_DIR, "processed")
    MEDIA_ROOT = BASE_DIR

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
        "--media_dir", MEDIA_ROOT,  # Manim internal output
        "-o", filename.replace(".py", ".mp4"),
        code_path, 
        "SimulationScene" # The class name we expect
    ]
    
    try:
        # Check if manim is in path, else try python -m manim
        if shutil.which("manim") is None:
             cmd[0] = "python"
             cmd.insert(1, "-m")
             cmd.insert(2, "manim")

        print(f"   Command: {' '.join(cmd)}")
        result = subprocess.run(cmd, capture_output=True, text=True, timeout=300)
        
        if result.returncode == 0:
            print(f"✅ Success: {filename}")
            
            # Locate output file
            # Manim structure: MEDIA_ROOT/videos/template/720p30/SimulationScene.mp4
            # OR MEDIA_ROOT/videos/filename/720p30/SimulationScene.mp4
            # We search recursively in MEDIA_ROOT/videos
            
            job_name = filename.replace(".py", "") # e.g. job_123_v1
            search_start = os.path.join(MEDIA_ROOT, "videos")
            
            found_src = None
            
            # Targeted search first
            possible_path = os.path.join(search_start, job_name, "720p30", "SimulationScene.mp4")
            if os.path.exists(possible_path):
                found_src = possible_path
            else:
                # Fallback: Search for any .mp4 created in last 1 min? 
                # Or just walk.
                print(f"⚠️ File not found at {possible_path}. Searching in {search_start}...")
                for root, dirs, files in os.walk(search_start):
                    if "SimulationScene.mp4" in files:
                        found_src = os.path.join(root, "SimulationScene.mp4")
                        break
                    
                    # Sometimes manim names it after the file output name if -o is used?
                    # We used -o filename.replace(".py", ".mp4")
                    # So expected file is expected output name.
                    target_name = filename.replace(".py", ".mp4")
                    if target_name in files:
                        found_src = os.path.join(root, target_name)
                        break

            dst = os.path.join(OUTPUT_DIR, filename.replace(".py", ".mp4"))
            
            if found_src and os.path.exists(found_src):
                # Ensure destination directory exists
                os.makedirs(os.path.dirname(dst), exist_ok=True)
                shutil.move(found_src, dst)
                print(f"   Moved to: {dst}")
                return True, "Success"
            else:
                return False, f"Manim ran, but output file not found. Checked {search_start}"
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
