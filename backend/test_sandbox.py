import asyncio
import httpx
import time

async def test_sandbox():
    url = "http://localhost:8000/test-render"
    print(f"🚀 Sending Render Request to {url}...")
    
    start = time.time()
    async with httpx.AsyncClient(timeout=120.0) as client:
        try:
            response = await client.post(url)
            print(f"Response Status: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                print("\n✅ SUCCESS!")
                print(f"Status: {data.get('status')}")
                print(f"Video: {data.get('video')}")
                print(f"Time Taken: {time.time() - start:.2f}s")
            else:
                print("\n❌ FAILURE")
                print(f"Error: {response.text}")
                
        except Exception as e:
            print(f"\n❌ EXCEPTION: {e}")

if __name__ == "__main__":
    asyncio.run(test_sandbox())
