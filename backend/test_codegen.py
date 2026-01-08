import asyncio
from app.services.codegen import injector
from app.services.sandbox import Sandbox
import uuid
import os

async def test_pipeline():
    print("🚀 Starting End-to-End Pipeline Test...")
    
    # 1. Generate Code (The Brain)
    print("\n🧠 Step 1: Generating Code (Template Injection)...")
    try:
        params = {
            "LENGTH": 3.0,
            "GRAVITY": 9.8,
            "INITIAL_ANGLE": 0.5,
            "DAMPING": 0.1
        }
        code = injector.generate_code("pendulum", params)
        print("✅ Code Generated successfully.")
        print(f"Snippet: {code[:100]}...")
    except Exception as e:
        print(f"❌ Codegen Failed: {e}")
        return

    # 2. Render Code (The Hands)
    print("\n🤚 Step 2: Dispatching to Sandbox...")
    job_id = f"pipeline_test_{uuid.uuid4().hex[:8]}"
    
    try:
        video_path = await Sandbox.run_simulation(code, job_id)
        print(f"✅ Render Success!")
        print(f"🎥 Video Path: {video_path}")
        
        # Verify file actually exists
        # Note: mapped path vs internal path. 
        # Sandbox returns internal path. We need to check external shared path.
        # External: ./experiments/{filename}
        # Internal: /app/experiments/{filename}
        
        # Since we run this test from OUTSIDE the container (on host), 
        # we check the relative path ./experiments
        
        filename = os.path.basename(video_path) # e.g. pipeline_test_123.mp4
        local_path = os.path.join("..", "experiments", filename)
        
        if os.path.exists(local_path):
             print(f"✅ File verified on host filesystem: {local_path}")
        else:
             print(f"⚠️ File not found on host (check volume mapping): {local_path}")

    except Exception as e:
        print(f"❌ Render Failed: {e}")

if __name__ == "__main__":
    asyncio.run(test_pipeline())
