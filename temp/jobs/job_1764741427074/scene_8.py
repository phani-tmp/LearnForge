
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 8: The Importance of Scali", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup Axes for the Softmax/Sigmoid visualization
        axes = Axes(
            x_range=[-6, 6, 2],
            y_range=[0, 1.2, 0.5],
            x_length=9,
            y_length=5,
            axis_config={"include_tip": False, "color": GREY},
        )
        # Plot the sigmoid curve (proxy for Softmax activation)
        # Using standard numpy (np) which is available in Manim environment
        curve = axes.plot(lambda x: 1 / (1 + np.exp(-x)), color=BLUE, stroke_width=4)
        # --- SCENARIO 1: Large Dot Product (Problem) ---
        # Position at x=5 (Saturation region)
        large_val = 5.0
        large_y = 1 / (1 + np.exp(-large_val))
        dot = Dot(point=axes.c2p(large_val, large_y), color=YELLOW, radius=0.15)
        # Label for the large input
        label_large = Text("Large Dot Product", font_size=24).next_to(dot, UP, buff=0.2).shift(LEFT)
        # Visualizing the vanishing gradient (Flat tangent line)
        # Slope at x=5 is approx 0.006 (very flat)
        tangent_flat = Line(
            start=axes.c2p(large_val - 1.5, large_y),
            end=axes.c2p(large_val + 1.5, large_y),
            color=RED,
            stroke_width=4
        )
        text_vanishing = Text("Gradient ≈ 0", font_size=24, color=RED).next_to(tangent_flat, LEFT)
        # --- SCENARIO 2: Scaled Dot Product (Solution) ---
        # Position at x=1 (Active region) after scaling
        scaled_val = 1.0
        scaled_y = 1 / (1 + np.exp(-scaled_val))
        # Visualizing the healthy gradient (Steep tangent line)
        # Slope at x=1 is approx 0.2
        # Line points calculated: (1-1, 0.73-0.2) to (1+1, 0.73+0.2)
        tangent_steep = Line(
            start=axes.c2p(0, 0.53),
            end=axes.c2p(2, 0.93),
            color=GREEN,
            stroke_width=4
        )
        text_healthy = Text("Healthy Gradient", font_size=24, color=GREEN).next_to(tangent_steep, UP, buff=0.1).shift(LEFT)
        # Scaling instruction text
        text_scale = Text("Scale by 1 / sqrt(d)", font_size=32, color=TEAL).move_to(axes.c2p(-2, 0.8))
        # --- ANIMATION SEQUENCE ---
        # 1. Setup the graph
        self.play(Create(axes), Create(curve), run_time=1.5)
        # 2. Show the problem: Large Dot Product
        self.play(FadeIn(dot), Write(label_large))
        self.play(Create(tangent_flat), Write(text_vanishing))
        self.wait(1.5)
        # 3. Apply the solution: Scaling
        self.play(
            FadeOut(tangent_flat), 
            FadeOut(text_vanishing),
            FadeOut(label_large),
            Write(text_scale)
        )
        # 4. Move dot to the "healthy" region
        self.play(
            dot.animate.move_to(axes.c2p(scaled_val, scaled_y)),
            run_time=1.5
        )
        # 5. Show the result: Good Gradient
        self.play(Create(tangent_steep), Write(text_healthy))
        self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
