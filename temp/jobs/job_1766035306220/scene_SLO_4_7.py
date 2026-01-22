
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
        # 1. Setup Objects and Dimensions
        # Logic: q is d_head (tall), c is d_low (short), W_UK maps d_low to d_head (tall matrix)
        # Query Vector (q) - Tall (d_head)
        q_rect = Rectangle(height=3.0, width=0.8, color=BLUE, fill_opacity=0.5)
        q_grid = VGroup(*[
            Line(start=q_rect.get_corner(UL) + DOWN*i*0.75, end=q_rect.get_corner(UR) + DOWN*i*0.75).set_stroke(opacity=0.5)
            for i in range(1, 4)
        ])
        q_label = Text("q", font_size=36).next_to(q_rect, UP)
        q_group = VGroup(q_rect, q_grid, q_label).move_to(LEFT * 4.5)
        # Up-Projection Matrix (W_UK) - Tall (d_head x d_low)
        w_rect = Rectangle(height=3.0, width=1.6, color=YELLOW, fill_opacity=0.5)
        w_grid_h = VGroup(*[
            Line(start=w_rect.get_corner(UL) + DOWN*i*0.75, end=w_rect.get_corner(UR) + DOWN*i*0.75).set_stroke(opacity=0.5)
            for i in range(1, 4)
        ])
        w_grid_v = Line(start=w_rect.get_top(), end=w_rect.get_bottom()).set_stroke(opacity=0.5)
        w_label = Text("W_UK", font_size=36).next_to(w_rect, UP)
        w_group = VGroup(w_rect, w_grid_h, w_grid_v, w_label).move_to(LEFT * 1.5)
        # Latent Vector (c) - Short (d_low)
        c_rect = Rectangle(height=1.5, width=0.8, color=GREEN, fill_opacity=0.5)
        c_line = Line(start=c_rect.get_left(), end=c_rect.get_right()).set_stroke(opacity=0.5)
        c_label = Text("c", font_size=36).next_to(c_rect, UP)
        c_group = VGroup(c_rect, c_line, c_label).move_to(RIGHT * 2.5)
        # Title
        title = Text("Standard Attention Calculation", font_size=40).to_edge(UP)
        # --- ANIMATION START ---
        # Phase 1: Intro (0-4s)
        self.play(Write(title), run_time=1)
        self.play(
            FadeIn(q_group, shift=UP),
            FadeIn(w_group, shift=UP),
            FadeIn(c_group, shift=UP),
            run_time=2
        )
        # Visualizing the standard dependency: W_UK acts on c to make Key
        brace_key = Brace(VGroup(w_group, c_group), DOWN, buff=0.2)
        text_key = Text("Expands to Key", font_size=24, color=GREY_B).next_to(brace_key, DOWN)
        self.play(Create(brace_key), FadeIn(text_key), run_time=1)
        # Phase 2: The Absorption (4-12s)
        # Narration: "W-U-K is mathematically merged into the Query..."
        # Clear the old association
        self.play(
            FadeOut(brace_key), 
            FadeOut(text_key), 
            run_time=0.5
        )
        new_title = Text("Absorbed Matrix Multiplication", font_size=40, color=TEAL).to_edge(UP)
        self.play(Transform(title, new_title), run_time=1)
        # Move W_UK to associate with q instead
        # We move W_UK to the left
        self.play(
            w_group.animate.next_to(q_group, RIGHT, buff=0.1),
            run_time=1.5
        )
        # Create the merged object
        # The result of q^T * W_UK is a vector of dimension d_low (short)
        # So we transform the Tall q + Tall W into a Short Modified Query
        q_prime_rect = Rectangle(height=1.5, width=1.2, color=TEAL, fill_opacity=0.8)
        q_prime_line = Line(start=q_prime_rect.get_left(), end=q_prime_rect.get_right()).set_stroke(opacity=0.5)
        q_prime_label = Text("q'", font_size=36).next_to(q_prime_rect, UP)
        # Position it roughly where q and w met
        q_prime_group = VGroup(q_prime_rect, q_prime_line, q_prime_label).move_to(LEFT * 2)
        # Visualize the "Crunch" / Matrix Multiply
        self.play(
            ReplacementTransform(VGroup(q_group, w_group), q_prime_group),
            run_time=2
        )
        # Phase 3: The Result (12-19s)
        # Now we have q' (Short) and c (Short)
        # Move them closer to show interaction
        self.play(
            q_prime_group.animate.move_to(LEFT * 1),
            c_group.animate.move_to(RIGHT * 1),
            run_time=1.5
        )
        # Show connection (Dot Product)
        # Dashed lines connecting the two vectors
        connections = VGroup()
        start_points = [q_prime_rect.get_corner(UR), q_prime_rect.get_right(), q_prime_rect.get_corner(DR)]
        end_points = [c_rect.get_corner(UL), c_rect.get_left(), c_rect.get_corner(DL)]
        for s, e in zip(start_points, end_points):
            connections.add(DashedLine(start=s, end=e, color=YELLOW))
        self.play(Create(connections), run_time=1)
        # Final Text Label
        flop_text = Text("Reduced FLOPs", font_size=48, color=YELLOW).next_to(connections, DOWN, buff=1)
        self.play(Write(flop_text), run_time=1)
        # Highlight the efficiency
        box = SurroundingRectangle(VGroup(q_prime_group, c_group, connections), color=WHITE, buff=0.3)
        self.play(Create(box), run_time=1)
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.028
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
