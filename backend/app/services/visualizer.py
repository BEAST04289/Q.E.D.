import matplotlib.pyplot as plt
import io

class TrajectoryVisualizer:
    @staticmethod
    def plot_comparison(real_traj, sim_traj, score):
        """
        Generates a PNG debug image of the two trajectories.
        Returns bytes.
        """
        plt.figure(figsize=(6, 6))
        
        # Plot Real
        if real_traj:
            rx, ry = zip(*real_traj)
            plt.plot(rx, ry, 'b-', label='Real (Blue)', linewidth=2)
            plt.plot(rx[0], ry[0], 'bo') # Start
            
        # Plot Sim
        if sim_traj:
            sx, sy = zip(*sim_traj)
            plt.plot(sx, sy, 'r--', label='Sim (Red)', linewidth=2)
            plt.plot(sx[0], sy[0], 'ro') # Start
            
        plt.title(f"Trajectory Match Score: {score:.2f}")
        plt.legend()
        plt.grid(True)
        plt.gca().invert_yaxis() # Image coords (0,0 at top-left)
        
        buf = io.BytesIO()
        plt.savefig(buf, format='png')
        buf.seek(0)
        plt.close()
        
        return buf.getvalue()
