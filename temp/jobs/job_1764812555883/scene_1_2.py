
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
        # Create the Nodes representing time steps
        node_radius = 0.7
        spacing = 3.5
        # Define geometric shapes for nodes
        c1 = Circle(radius=node_radius, color=BLUE, fill_opacity=0.2)
        c2 = Circle(radius=node_radius, color=BLUE, fill_opacity=0.2)
        c3 = Circle(radius=node_radius, color=BLUE, fill_opacity=0.2)
        # Position nodes
        c2.move_to(ORIGIN)
        c1.next_to(c2, LEFT, buff=spacing)
        c3.next_to(c2, RIGHT, buff=spacing)
        nodes = VGroup(c1, c2, c3)
        # Define Text labels (No Text/LaTeX allowed)
        t1_label = Text("t-1", font="Arial", font_size=24).move_to(c1.get_center())
        t2_label = Text("t", font="Arial", font_size=24).move_to(c2.get_center())
        t3_label = Text("t+1", font="Arial", font_size=24).move_to(c3.get_center())
        labels = VGroup(t1_label, t2_label, t3_label)
        # Create connections (Arrows)
        arrow1 = Arrow(start=c1.get_right(), end=c2.get_left(), buff=0.1, color=TEAL)
        arrow2 = Arrow(start=c2.get_right(), end=c3.get_left(), buff=0.1, color=TEAL)
        arrows = VGroup(arrow1, arrow2)
        # --- Construct a Geometric Padlock (No external assets) ---
        lock_body = RoundedRectangle(corner_radius=0.1, height=0.5, width=0.6, color=RED, fill_opacity=0.8)
        lock_shackle = Arc(radius=0.2, start_angle=0, angle=PI, color=RED, stroke_width=4)
        lock_shackle.next_to(lock_body, UP, buff=-0.1)
        keyhole = Circle(radius=0.05, color=BLACK, fill_opacity=1).move_to(lock_body)
        padlock = VGroup(lock_shackle, lock_body, keyhole)
        padlock.move_to(c3.get_top() + UP * 0.5)
        # --- Data Packet ---
        packet = Circle(radius=0.15, color=YELLOW, fill_opacity=1)
        packet.move_to(c1.get_center())
        # --- Text for Emphasis ---
        wait_text = Text("WAITING...", font="Arial", color=RED, font_size=20)
        wait_text.next_to(padlock, UP)
        dependency_text = Text("Sequential Dependency", font="Arial", color=YELLOW, font_size=32)
        dependency_text.to_edge(UP)
        # --- ANIMATION SEQUENCE (Total ~14.27s) ---
        # 1. Setup Scene (2s)
        self.play(
            FadeIn(nodes),
            Write(labels),
            Create(arrows),
            FadeIn(dependency_text),
            run_time=2
        )
        # 2. Show Padlock on t+1 (1s)
        self.play(
            DrawBorderThenFill(padlock),
            run_time=1
        )
        # 3. Packet moves from t-1 to t (2s)
        # Narration: "This creates a critical dependency..."
        self.play(
            FadeIn(packet, scale=0.5),
            run_time=0.5
        )
        self.play(
            packet.animate.move_to(c2.get_center()),
            run_time=1.5,
            rate_func=smooth
        )
        # 4. Processing at 't' while 't+1' is locked (4s)
        # Narration: "...cannot process the fifth word until it has finished processing the fourth."
        # Visual: Node 't' pulses, Lock shakes, 'Waiting' appears
        self.play(
            c2.animate.set_fill(color=TEAL, opacity=0.5),
            Flash(c2, color=YELLOW, line_length=0.2),
            Wiggle(padlock, scale_value=1.2, rotation_angle=0.1 * PI),
            FadeIn(wait_text),
            run_time=2
        )
        self.play(
            c2.animate.set_fill(color=BLUE, opacity=0.2), # Reset fill
            Wiggle(padlock, scale_value=1.2, rotation_angle=0.1 * PI), # Still waiting
            run_time=2
        )
        # 5. Pass forward and Unlock (3s)
        # Narration: "The internal state, or memory, must be passed forward step-by-step..."
        self.play(
            FadeOut(wait_text),
            packet.animate.move_to(c3.get_center()),
            padlock.animate.shift(UP * 0.2).set_opacity(0), # Unlock dissolve
            run_time=2
        )
        # 6. Final State Emphasis (2.27s)
        # Narration: "...creating an unbreakable chain."
        chain_group = VGroup(c1, arrow1, c2, arrow2, c3)
        self.play(
            chain_group.animate.set_color(YELLOW),
            packet.animate.set_opacity(0),
            run_time=2.276
        )
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(14.276)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
