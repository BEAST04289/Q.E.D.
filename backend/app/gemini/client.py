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
        
        # Initialize models
        # Using Gemini 3 Preview models found in API list
        self.multimodal_model = genai.GenerativeModel('gemini-3-pro-preview') 
        self.flash_model = genai.GenerativeModel('gemini-3-flash-preview')
        
    async def analyze_video_frame(self, frame_path: str, prompt: str):
        """
        Analyzes a single video frame with text prompt.
        """
        # Upload the file
        img = genai.upload_file(frame_path)
        
        response = self.multimodal_model.generate_content([prompt, img])
        return response.text

    async def deep_think(self, context: str, prompt: str):
        """
        Simulates Deep Think reasoning chain.
        """
        # In Gemini 3, this would enable specific reasoning tokens.
        # For now, we prompt engineer it.
        full_prompt = f"Context: {context}\n\nTask: {prompt}\n\nThinking Process:"
        response = self.multimodal_model.generate_content(full_prompt)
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
        response = self.flash_model.generate_content(full_prompt)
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
        response = self.flash_model.generate_content(prompt)
        text = response.text.replace("```json", "").replace("```", "").strip()
        
        try:
            import json
            return json.loads(text)
        except json.JSONDecodeError:
            print(f"❌ Gemini JSON Error: {text}")
            return {"hypothesis": "Parsing Error", "new_params": current_params}

# Singleton instance
gemini_client = GeminiClient()
