import asyncio
from dotenv import load_dotenv, find_dotenv
import os

# Explicitly load local .env
env_file = find_dotenv()
print(f"DEBUG: Found .env at: {env_file}")
load_dotenv(env_file)

# Import client AFTER loading env
from app.gemini.client import gemini_client
import google.generativeai as genai

async def test_connection():
    api_key = os.getenv('GEMINI_API_KEY')
    if not api_key:
        print("❌ FAILURE: GEMINI_API_KEY not found in environment variables.")
        return False
    
    print(f"Testing API Key: {api_key[:10]}...")

    output_log = []
    
    # LIST AVAILABLE MODELS
    try:
        output_log.append("--- Available Models ---")
        models = [m.name for m in genai.list_models() if 'generateContent' in m.supported_generation_methods]
        output_log.extend(models)
        output_log.append("------------------------")
    except Exception as e:
        output_log.append(f"Could not list models: {e}")

    try:
        # Simple text prompt
        model = gemini_client.flash_model
        response = await model.generate_content_async("Hello")
        output_log.append(f"SUCCESS: {response.text}")
    except Exception as e:
        output_log.append(f"FAILURE: {e}")

    with open("status.txt", "w", encoding="utf-8") as f:
        f.write("\n".join(output_log))

    return True

if __name__ == "__main__":
    asyncio.run(test_connection())
