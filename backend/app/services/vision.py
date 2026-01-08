import cv2
import numpy as np
from pathlib import Path

class VisionService:
    @staticmethod
    def extract_trajectory(video_path: str, max_frames: int = 300) -> list[tuple[float, float]]:
        """
        Analyzes a video and returns the path of the darkest moving object.
        Returns a list of (x, y) coordinates normalized to [0, 1].
        """
        if not os.path.exists(video_path):
            raise FileNotFoundError(f"Video not found: {video_path}")

        cap = cv2.VideoCapture(video_path)
        trajectory = []
        frame_count = 0
        
        while cap.isOpened() and frame_count < max_frames:
            ret, frame = cap.read()
            if not ret:
                break
            
            # 1. Convert to Grayscale
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # 2. Thresholding (Find dark objects)
            # You might need to invert this if the background is dark and object is light
            # For now, we assume light background, dark object (like a whiteboard)
            _, thresh = cv2.threshold(gray, 80, 255, cv2.THRESH_BINARY_INV)
            
            # 3. Find Contours
            contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            
            if contours:
                # Find the largest contour (the bob)
                largest_contour = max(contours, key=cv2.contourArea)
                
                # Minimum area check to avoid noise
                if cv2.contourArea(largest_contour) > 50:
                    # 4. Calculate Center of Mass (Centroid)
                    M = cv2.moments(largest_contour)
                    if M["m00"] != 0:
                        cx = int(M["m10"] / M["m00"])
                        cy = int(M["m01"] / M["m00"])
                        
                        # Normalize to 0-1 range based on resolution
                        height, width = frame.shape
                        norm_x = cx / width
                        norm_y = cy / height
                        
                        trajectory.append((norm_x, norm_y))
            
            frame_count += 1
            
        cap.release()
        return trajectory
    
    @staticmethod
    def resample_trajectory(traj: list[tuple[float, float]], num_points: int = 100) -> list[tuple[float, float]]:
        """
        Resamples a trajectory to have exactly `num_points` using linear interpolation.
        """
        if len(traj) < 2:
            return traj
            
        # 1. Calculate cumulative distance
        dists = [0.0]
        for i in range(1, len(traj)):
            d = np.linalg.norm(np.array(traj[i]) - np.array(traj[i-1]))
            dists.append(dists[-1] + d)
            
        total_length = dists[-1]
        if total_length == 0:
            return [traj[0]] * num_points
            
        # 2. Interpolate
        new_traj = []
        # We want points at 0%, 1%, ... 100% of total length
        target_dists = np.linspace(0, total_length, num_points)
        
        # Current segment index
        curr_idx = 0
        
        for t in target_dists:
            while curr_idx < len(dists) - 1 and dists[curr_idx+1] < t:
                curr_idx += 1
                
            # Interpolate between curr_idx and curr_idx+1
            if curr_idx >= len(dists) - 1:
                new_traj.append(traj[-1])
                continue
                
            start_dist = dists[curr_idx]
            end_dist = dists[curr_idx+1]
            segment_len = end_dist - start_dist
            
            if segment_len == 0:
                 new_traj.append(traj[curr_idx])
            else:
                alpha = (t - start_dist) / segment_len
                # Linear interp
                p1 = np.array(traj[curr_idx])
                p2 = np.array(traj[curr_idx+1])
                new_p = p1 + alpha * (p2 - p1)
                new_traj.append(tuple(new_p))
                
        return new_traj

    @staticmethod
    def compare_trajectories(real_traj: list[tuple[float, float]], sim_traj: list[tuple[float, float]]) -> float:
        """
        Calculates the similarity using Discrete Fréchet Distance after resampling.
        """
        if not real_traj or not sim_traj:
            return 0.0

        # Resample both to 50 points (fast & accurate enough)
        real_resampled = VisionService.resample_trajectory(real_traj, 50)
        sim_resampled = VisionService.resample_trajectory(sim_traj, 50)

        n = len(real_resampled)
        m = len(sim_resampled)
        
        ca = np.ones((n, m)) * -1

        def _c(i, j):
            if ca[i, j] > -1:
                return ca[i, j]
            
            d = np.linalg.norm(np.array(real_resampled[i]) - np.array(sim_resampled[j]))
            
            if i == 0 and j == 0:
                ca[i, j] = d
            elif i > 0 and j == 0:
                ca[i, j] = max(_c(i-1, 0), d)
            elif i == 0 and j > 0:
                ca[i, j] = max(_c(0, j-1), d)
            elif i > 0 and j > 0:
                ca[i, j] = max(min(_c(i-1, j), _c(i-1, j-1), _c(i, j-1)), d)
            else:
                ca[i, j] = float("inf")
            return ca[i, j]

        frechet_dist = _c(n-1, m-1)
        
        sensitivity = 10.0 
        score = 1.0 / (1.0 + frechet_dist * sensitivity)
        
        return score

vision_service = VisionService()
