import asyncio
import json
from app.gemini.client import gemini_client
from app.services.codegen import injector
from app.services.sandbox import Sandbox
from app.services.vision import vision_service
import os

class ReasoningEngine:
    async def predict_physics(self, phenomenon: str, params: dict) -> dict:
        """
        Act 3: 'I CAN THINK'.
        Predicts behavior before simulation (e.g. Period T).
        """
        print(f"🧠 [Prediction] Deriving physics for {phenomenon}...")
        
        # We ask Gemini to derive the value
        prompt = f"""
        You are Q.E.D.
        Task: Calculate the theoretical prediction for this system.
        System: {phenomenon}
        Parameters: {params}
        
        Example Output:
        - For Pendulum: Calculate Period T = 2*pi*sqrt(L/g)
        - For Projectile: Calculate Range R or Max Height H
        
        Return JSON ONLY:
        {{
            "prediction_label": "Period T",
            "prediction_value": "1.23s",
            "formula_latex": "T = 2\\pi\\sqrt{L/g}",
            "explanation": "Based on length 3.0m..."
        }}
        """
        # Use simple model for math
        response = await gemini_client.flash_model.generate_content_async(prompt)
        text = response.text.replace("```json", "").replace("```", "").strip()
        
        try:
            return json.loads(text)
        except:
            return {
                "prediction_label": "Unknown", 
                "prediction_value": "N/A", 
                "explanation": "Could not derive."
            }

    async def analyze_and_refine(self, job_id: str, real_video_path: str, phenomenon: str, params: dict):
        """
        The Core Logic of Q.E.D. (The 'Newton Loop')
        1. Simulate based on initial parameters.
        2. Compare Real vs. Sim.
        3. If match -> SUCCESS.
        4. If mismatch -> Ask Gemini 'WHY?', refine params, and retry.
        """
        print(f"🧠 [Reasoning] Starting Newton Loop for {job_id}...")
        
        # Iteration 1: Initial Simulation
        print(f"   [Step 1] Initial Simulation ({phenomenon})...")
        code_v1 = injector.generate_code(phenomenon, params)
        sim_video_v1 = await Sandbox.run_simulation(code_v1, f"{job_id}_v1")
        
        # Vision Extraction
        print(f"   [Step 2] Vision Analysis...")
        # Note: In production we'd extract from the uploaded file. 
        # For prototype/hackathon, we assume these paths are accessible.
        real_traj = vision_service.extract_trajectory(real_video_path)
        sim_traj_v1 = vision_service.extract_trajectory(sim_video_v1)
        
        # Comparison
        score_v1 = vision_service.compare_trajectories(real_traj, sim_traj_v1)
        print(f"   [Step 3] Initial Match Score: {score_v1:.4f}")
        
        if score_v1 > 0.85:
            print("   ✅ Perfect Match! No correction needed.")
            return {
                "status": "converged",
                "final_video": sim_video_v1,
                "score": score_v1,
                "iterations": 1,
                "params": params
            }
            
        # Iteration 2: Refinement (The "Newton Moment")
        print("   ⚠️ Mismatch Detected. Entering Deep Think...")
        
        # Ask Gemini to diagnose
        diagnosis = await gemini_client.reformulate_physics(
            phenomenon=phenomenon,
            real_traj=real_traj,
            sim_traj=sim_traj_v1,
            current_params=params
        )
        
        print(f"   [Deep Think] Hypothesis: {diagnosis.get('hypothesis')}")
        print(f"   [Deep Think] Adjustment: {diagnosis.get('new_params')}")
        
        # Re-Simulate
        params_v2 = diagnosis.get('new_params')
        code_v2 = injector.generate_code(phenomenon, params_v2)
        sim_video_v2 = await Sandbox.run_simulation(code_v2, f"{job_id}_v2")
        
        # Re-Evaluate
        sim_traj_v2 = vision_service.extract_trajectory(sim_video_v2)
        score_v2 = vision_service.compare_trajectories(real_traj, sim_traj_v2)
        print(f"   [Step 4] Refined Match Score: {score_v2:.4f}")
        
        return {
            "status": "corrected",
            "final_video": sim_video_v2,
            "score": score_v2,
            "iterations": 2,
            "initial_params": params,
            "final_params": params_v2,
            "hypothesis": diagnosis.get('hypothesis')
        }

reasoning_engine = ReasoningEngine()
