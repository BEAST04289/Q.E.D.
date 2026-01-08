from app.services.vision import vision_service
import numpy as np

def test_comparison():
    print("👁️ Testing Vision Comparison Logic (Fréchet Distance)...")
    
    # Case 1: Identical Trajectories (Perfect Match)
    t1 = [(0,0), (1,1), (2,2)]
    t2 = [(0,0), (1,1), (2,2)]
    score = vision_service.compare_trajectories(t1, t2)
    print(f"Test 1 (Identical): Score = {score:.4f} (Expected ~1.0)")
    assert score > 0.99, "Identical trajectories should match perfectly."

    # Case 2: Slight Offset (Good Match)
    t3 = [(0.1, 0.1), (1.1, 1.1), (2.1, 2.1)]
    score = vision_service.compare_trajectories(t1, t3)
    print(f"Test 2 (Offset): Score = {score:.4f} (Expected > 0.5)")
    
    # Case 3: Different Shape (Bad Match)
    t4 = [(0,0), (1,1), (0,0)] # Triangle
    score = vision_service.compare_trajectories(t1, t4)
    print(f"Test 3 (Mismatch): Score = {score:.4f} (Expected Low)")
    
    # Case 4: Different Lengths (Robustness)
    t5 = [(0,0), (0.5, 0.5), (1,1), (1.5, 1.5), (2,2)] # More points
    score = vision_service.compare_trajectories(t1, t5)
    print(f"Test 4 (Different Lengths): Score = {score:.4f} (Expected High)")
    assert score > 0.95, "Interpolated trajectories should still match."

    print("✅ All Vision Tests Passed.")

if __name__ == "__main__":
    test_comparison()
