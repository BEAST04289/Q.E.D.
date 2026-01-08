from manim import *
import numpy as np

class SimulationScene(Scene):
    def construct(self):
        # --- Parameters Injected by Gemini ---
        L = {{LENGTH}}           # Length in meters (e.g., 2.5)
        g = {{GRAVITY}}          # Gravity (e.g., 9.8)
        theta0 = {{INITIAL_ANGLE}} # Initial angle in radians (e.g., 0.5)
        damping = {{DAMPING}}    # Damping coefficient (e.g., 0.1)
        # -------------------------------------

        # Visual Scaling (Map meters to screen units)
        # Manim screen height is 8.0 units (-4 to 4)
        # We scale so the pendulum fits nicely.
        scale_factor = 3.5 / L 
        
        pivot = Dot(ORIGIN + UP*3, color=WHITE)
        
        # Physics Function
        def get_coords(t):
            omega = np.sqrt(g / L)
            # Simple harmonic motion approximation with damping
            # For large angles, this is an approximation, but visual is fine
            theta = theta0 * np.exp(-damping * t) * np.cos(omega * t)
            
            x = L * np.sin(theta)
            y = -L * np.cos(theta)
            
            # Apply visual scaling and offset to pivot
            return pivot.get_center() + np.array([x * scale_factor, y * scale_factor, 0])

        bob = Dot(get_coords(0), color=BLUE, radius=0.2)
        string = always_redraw(lambda: Line(pivot.get_center(), bob.get_center(), color=WHITE, stroke_width=2))
        
        # Labels
        label = MathTex(f"L = {L}m").next_to(pivot, RIGHT)
        
        self.add(pivot, string, bob, label)
        
        # Animation
        # We simulate 10 seconds of physics
        run_time = 10
        self.play(
            UpdateFromAlphaFunc(bob, lambda m, a: m.move_to(get_coords(a * run_time))),
            run_time=run_time, 
            rate_func=linear
        )
