import httpx
import os
import glob

async def test_analyze():
    print("🚀 Testing /analyze endpoint...")
    
    # 1. Find a video file
    mp4_files = glob.glob("../experiments/*.mp4")
    if not mp4_files:
        print("❌ No videos found in experiments/ folder to test with.")
        return

    video_path = mp4_files[0]
    print(f"📄 Uploading: {video_path}")
    
    url = "http://localhost:8000/analyze"
    
    async with httpx.AsyncClient(timeout=120.0) as client:
        try:
            files = {'file': open(video_path, 'rb')}
            response = await client.post(url, files=files)
            
            print(f"Status Code: {response.status_code}")
            if response.status_code == 200:
                print("✅ Analysis Success!")
                print(response.json())
            else:
                print(f"❌ Analysis Failed: {response.text}")
                
        except Exception as e:
            print(f"❌ Exception: {e}")

if __name__ == "__main__":
    import asyncio
    asyncio.run(test_analyze())
