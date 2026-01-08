from manim import *
import numpy as np

class SimulationScene(Scene):
    def construct(self):
        # --- Parameters ---
        v0 = {{VELOCITY}}        # Initial velocity (m/s)
        theta_deg = {{ANGLE}}    # Launch angle (degrees)
        g = {{GRAVITY}}          # Gravity (9.8)
        h0 = {{HEIGHT}}          # Initial height (m)
        # ------------------

        # Physics
        theta = np.deg2rad(theta_deg)
        vx = v0 * np.cos(theta)
        vy = v0 * np.sin(theta)
        
        # Calculate scaling to fit screen
        # Max height ~ (vy^2)/(2g) + h0
        # Max range ~ v0*cos(theta) * (flight_time)
        H_max = (vy**2)/(2*g) + h0 + 1
        scale = 6.0 / H_max # Fit height into ~6 units
        
        # Ground
        ground = Line(LEFT*7, RIGHT*7).shift(DOWN*3)
        self.add(ground)
        
        # Ball
        ball = Dot(radius=0.15, color=RED)
        
        # Origin (Start point)
        start_pos = DOWN*3 + LEFT*4 + UP*(h0 * scale)
        ball.move_to(start_pos)
        
        path = TracedPath(ball.get_center, stroke_opacity=0.5, stroke_color=RED)
        self.add(ball, path)
        
        label = MathTex(f"v_0 = {v0}m/s, \\theta = {theta_deg}^\\circ").to_edge(UP)
        self.add(label)

        # Animation
        total_time = (vy + np.sqrt(vy**2 + 2*g*h0)) / g
        
        def update_ball(m, dt):
            # We track time in m.time (custom attribute we allow)
            # Or just use the time_tracker logic
            # Simpler: use alpha
            pass

        self.play(
            UpdateFromAlphaFunc(ball, lambda m, a: m.move_to(
                start_pos + np.array([
                    vx * (a * total_time) * scale,
                    ((vy * (a * total_time)) - (0.5 * g * (a * total_time)**2)) * scale,
                    0
                ])
            )),
            run_time=total_time,
            rate_func=linear
        )
