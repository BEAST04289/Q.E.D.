from manim import *
import numpy as np

class SimulationScene(Scene):
    def construct(self):
        # --- Parameters ---
        k = {{STIFFNESS}}    # Spring constant (N/m)
        m = {{MASS}}         # Mass (kg)
        A = {{AMPLITUDE}}    # Amplitude (m)
        damping = {{DAMPING}}
        # ------------------
        
        omega = np.sqrt(k / m)
        T = 2 * np.pi / omega
        
        # Scaling
        # Amplitude A corresponds to visual width A * scale
        scale = 2.0 / A if A > 0 else 1.0
        
        ceiling = Line(LEFT*2, RIGHT*2).shift(UP*3)
        self.add(ceiling)
        
        mass_obj = Square(side_length=1.0, color=BLUE, fill_opacity=0.5)
        
        # equilibrium point
        eq_y = 1.0 
        
        def get_y(t):
            # y = A * cos(omega * t) * exp(-damping*t)
            displacement = A * np.cos(omega * t) * np.exp(-damping * t)
            return eq_y - (displacement * scale)

        mass_obj.move_to(UP * get_y(0))
        
        # Spring line connects ceiling to mass
        spring = always_redraw(lambda: Line(
            ceiling.get_center(), 
            mass_obj.get_top(), 
            color=WHITE, 
            stroke_width=2
        ))
        
        self.add(mass_obj, spring)
        
        label = MathTex(f"k={k}, m={m}").next_to(ceiling, UP)
        self.add(label)
        
        self.play(
            UpdateFromAlphaFunc(mass_obj, lambda m, a: m.move_to(
                np.array([0, get_y(a * 10), 0])
            )),
            run_time=10,
            rate_func=linear
        )
