
from manim import *

class SimulationScene(Scene):
    def construct(self):
        c = Circle(color=RED, fill_opacity=0.5)
        self.play(DrawBorderThenFill(c), run_time=2)
        self.wait()
