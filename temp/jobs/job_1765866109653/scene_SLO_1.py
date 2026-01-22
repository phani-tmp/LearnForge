
from manim import *
import numpy as np
import random
import math

# Optional imports (will work if installed)
try:
    from manim_physics import *
except ImportError:
    pass
try:
    from manim_ml.neural_network import NeuralNetwork, FeedForwardLayer
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Setup the split screen divider
        divider = Line(UP * 4, DOWN * 4, stroke_width=2, color=WHITE)
        left_center = LEFT * 3.5
        right_center = RIGHT * 3.5
        # --- LEFT SIDE: THE WRONG VIEW (Explosion) ---
        # Create the "Grenade"
        grenade = Circle(radius=0.2, color=WHITE, fill_opacity=1, fill_color=WHITE)
        grenade.move_to(left_center)
        # Create shrapnel (lines radiating outward)
        shrapnel = VGroup()
        for i in range(30):
            angle = i * (2 * 3.14159 / 30) # 2*pi / 30
            # Create a line pointing outwards
            ray = Line(ORIGIN, RIGHT * 0.1, color=ORANGE)
            ray.rotate(angle)
            ray.move_to(left_center)
            shrapnel.add(ray)
        # Label for Left Side
        text_wrong = Text("Explosion IN Space", font_size=24, color=RED)
        text_wrong.next_to(divider, LEFT, buff=1).to_edge(UP)
        # The Big Red X
        red_x = VGroup(
            Line(UL, DR, color=RED, stroke_width=8),
            Line(UR, DL, color=RED, stroke_width=8)
        ).scale(1.5).move_to(left_center)
        # --- RIGHT SIDE: THE RIGHT VIEW (Expansion) ---
        # Create a Neon Grid (NumberPlane) masked to the right side roughly
        # We scale it down initially to show expansion
        space_grid = NumberPlane(
            x_range=[-8, 8, 1],
            y_range=[-6, 6, 1],
            background_line_style={
                "stroke_color": TEAL,
                "stroke_width": 2,
                "stroke_opacity": 0.8
            },
            axis_config={"stroke_opacity": 0} # Hide axes, show grid only
        )
        space_grid.move_to(right_center)
        space_grid.scale(0.2) # Start very compressed (dense)
        # Add "Galaxies" (dots) to the grid to show them moving WITH space
        galaxies = VGroup()
        # Manually place a few dots relative to grid coordinates
        galaxy_coords = [
            UP * 0.5 + RIGHT * 0.5,
            UP * -0.5 + LEFT * 0.5,
            UP * 0.5 + LEFT * 0.5,
            DOWN * 0.5 + RIGHT * 0.5
        ]
        for coord in galaxy_coords:
            dot = Circle(radius=0.08, color=YELLOW, fill_opacity=1)
            dot.move_to(right_center + coord * 0.2) # Match initial grid scale
            galaxies.add(dot)
        grid_group = VGroup(space_grid, galaxies)
        # Label for Right Side
        text_right = Text("Expansion OF Space", font_size=24, color=TEAL)
        text_right.next_to(divider, RIGHT, buff=1).to_edge(UP)
        # Center Overlay Text
        final_text = Text("NOT an explosion IN space", font_size=48, color=YELLOW)
        final_text.add_background_rectangle(color=BLACK, opacity=0.8)
        # --- ANIMATION SEQUENCE (approx 13s) ---
        # 1. Setup Split Screen (1s)
        self.play(Create(divider), run_time=1)
        # 2. Left Side: The Explosion (3s)
        self.play(FadeIn(grenade), Write(text_wrong), run_time=1)
        self.play(
            FadeOut(grenade),
            # Expand shrapnel outward
            shrapnel.animate.arrange_in_grid(rows=1, buff=0).scale(20).set_opacity(0),
            run_time=1.5,
            rate_func=linear
        )
        # Slam the X down
        self.play(Create(red_x), run_time=0.5)
        # 3. Right Side: The Expansion (5s)
        # Show the dense grid appearing
        self.play(
            FadeIn(grid_group), 
            Write(text_right),
            run_time=1.5
        )
        # Animate the grid stretching out (scaling up)
        # The galaxies move apart because they are grouped with the grid or we animate them similarly
        self.play(
            space_grid.animate.scale(5),
            # We must manually scale positions of galaxies to match the grid expansion
            galaxies.animate.scale(5),
            run_time=3.5,
            rate_func=smooth
        )
        # 4. Final Text Overlay (4s)
        self.play(Write(final_text), run_time=1.5)
        self.wait(2.6)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.148
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
