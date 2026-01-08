import os
import google.generativeai as genai
from dotenv import load_dotenv

load_dotenv()

class GeminiClient:
    def __init__(self):
        api_key = os.getenv("GEMINI_API_KEY")
        if not api_key:
            print("Warning: GEMINI_API_KEY not found in environment variables.")
        
        genai.configure(api_key=api_key)
        
        # Initialize Gemini Clients
        # Use gemini-2.0-flash-exp for high-volume vision tasks to avoid Quota restrictions
        self.multimodal_model = genai.GenerativeModel("gemini-2.0-flash-exp")
        # Keep flash model for code generation/light tasks
        self.flash_model = genai.GenerativeModel('gemini-2.0-flash-exp')
        
    async def analyze_video_frame(self, frame_path: str, prompt: str):
        """
        Analyzes a single video frame with text prompt.
        """
        # Upload the file
        # Note: upload_file is sync, but typically fast for images. 
        # For strict async, run in executor, but for hackathon this is fine.
        img = genai.upload_file(frame_path)
        
        response = await self.multimodal_model.generate_content_async([prompt, img])
        return response.text

    async def deep_think(self, context: str, prompt: str):
        """
        Simulates Deep Think reasoning chain.
        """
        # In Gemini 3, this would enable specific reasoning tokens.
        # For now, we prompt engineer it.
        full_prompt = f"Context: {context}\n\nTask: {prompt}\n\nThinking Process:"
        response = await self.multimodal_model.generate_content_async(full_prompt)
        return response.text

    async def generate_code(self, context: str, prompt: str) -> str:
        """
        Generates clean Python/Manim code.
        """
        full_prompt = (
            f"Context: {context}\n"
            f"Task: {prompt}\n"
            "Output strictly the Python code. No markdown backticks."
        )
        response = await self.flash_model.generate_content_async(full_prompt)
        # Strip backticks if model ignored instruction
        clean_code = response.text.replace("```python", "").replace("```", "").strip()
        return clean_code

    async def reformulate_physics(self, phenomenon: str, real_traj: list, sim_traj: list, current_params: dict) -> dict:
        """
        The 'Deep Think' Logic.
        Analyzes the discrepancy between Reality and Simulation.
        Hypothesizes a physical correction (e.g., "Add Damping").
        """
        prompt = f"""
        You are Q.E.D., a computational physicist.
        
        System: {phenomenon}
        Current Parameters: {current_params}
        
        Observation:
        - Real Trajectory (Sample): {real_traj[:5]}...
        - Sim Trajectory (Sample): {sim_traj[:5]}...
        
        The simulation does NOT match reality. 
        Diagnose the physical reason (e.g., Air Resistance, Friction, Wrong Initial Angle).
        
        Return JSON ONLY:
        {{
            "hypothesis": "Explanation of the error",
            "new_params": {{ ...refined parameters... }}
        }}
        """
        
        # Use multimodal model or flash depending on token cost. Flash is fine here.
        # Fixed: Async call
        response = await self.flash_model.generate_content_async(prompt)
        text = response.text.replace("```json", "").replace("```", "").strip()
        
        try:
            import json
            return json.loads(text)
        except json.JSONDecodeError:
            print(f"❌ Gemini JSON Error: {text}")
            return {"hypothesis": "Parsing Error", "new_params": current_params}

# Singleton instance
gemini_client = GeminiClient()
