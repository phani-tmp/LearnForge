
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

class MyScene(ThreeDScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Create the main rotor body (Top-down view)
        rotor_radius = 2.8
        rotor_body = Circle(radius=3.2, color=GREY_C, fill_opacity=0.3).set_stroke(color=WHITE, width=4)
        hub = Circle(radius=0.6, color=GREY_D, fill_opacity=0.8).set_stroke(color=WHITE, width=2)
        hub_detail = Circle(radius=0.2, color=BLACK, fill_opacity=1)
        # Create 24 slots arranged radially
        slots = VGroup()
        num_slots = 24
        for i in range(num_slots):
            angle = i * (2 * PI / num_slots)
            x = rotor_radius * np.cos(angle)
            y = rotor_radius * np.sin(angle)
            slot = Circle(radius=0.25, color=GREY_A, stroke_width=2)
            slot.move_to(np.array([x, y, 0]))
            slots.add(slot)
        # Group the centrifuge parts
        centrifuge = VGroup(rotor_body, hub, hub_detail, slots)
        # Animation: Introduce the Centrifuge
        self.play(
            FadeIn(rotor_body),
            Create(slots),
            FadeIn(hub),
            FadeIn(hub_detail),
            run_time=2.5
        )
        self.wait(1)
        # Create Test Tubes (Imbalanced configuration: indices 0, 1, 6)
        # This creates a cluster on one side, ensuring imbalance
        tube_indices = [0, 1, 6]
        tubes = VGroup()
        for idx in tube_indices:
            # Blue filled circles representing liquid in tubes
            t = Circle(radius=0.2, color=BLUE, fill_opacity=0.9, stroke_color=WHITE, stroke_width=1)
            t.move_to(slots[idx].get_center())
            tubes.add(t)
        # Animation: Insert tubes
        # Narrator: "This typically occurs when tubes are inserted... at random"
        self.play(
            FadeIn(tubes, lag_ratio=0.3, shift=DOWN * 0.5),
            run_time=2.5
        )
        self.wait(2)
        # Visualization: The Error State
        # Narrator: "...flagging a critical imbalance in the rotor."
        error_text = Text("Err 01", font_size=72, color=RED, weight="BOLD").set_stroke(color=BLACK, width=2, opacity=0.8)
        error_bg = Rectangle(width=4, height=1.5, color=BLACK, fill_opacity=0.7).set_stroke(width=0)
        error_group = VGroup(error_bg, error_text).move_to(ORIGIN)
        # Tubes turn red to indicate the source of the problem
        # Force vectors to visualize the uneven pull
        force_arrows = VGroup()
        for t in tubes:
            # Vector pointing outward from center through tube
            direction = t.get_center() - ORIGIN
            arrow = Arrow(start=t.get_center(), end=t.get_center() + direction * 0.5, color=RED, buff=0)
            force_arrows.add(arrow)
        self.play(
            tubes.animate.set_color(RED),
            Create(force_arrows),
            run_time=1.5
        )
        # Flash the error message
        self.play(FadeIn(error_group), run_time=0.5)
        # Pulse the error to simulate an alarm visual
        for _ in range(2):
            self.play(
                error_text.animate.scale(1.1).set_color(RED_A),
                run_time=0.5
            )
            self.play(
                error_text.animate.scale(1/1.1).set_color(RED),
                run_time=0.5
            )
        self.wait(2.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.996
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
