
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
        # Scene 3: Match The Mass - Visualizing the Meniscus Level - Part 1
        # Duration: ~9.86 seconds
        # Setup the visual elements
        # 1. Centrifuge Rotor (Top-down)
        rotor_radius = 3.0
        rotor_color = GREY_D
        rotor_stroke = GREY_A
        rotor = Circle(radius=rotor_radius, fill_color=rotor_color, fill_opacity=0.8, color=rotor_stroke, stroke_width=4)
        # Center hub
        hub = Circle(radius=0.5, fill_color=BLACK, fill_opacity=1, color=GREY_B)
        hub_detail = Circle(radius=0.1, fill_color=GREY_E, fill_opacity=1)
        center_mech = VGroup(hub, hub_detail)
        # 2. 24 Slots
        slots = VGroup()
        slot_distance = 2.2
        num_slots = 24
        # Store positions for tube placement later
        slot_positions = []
        for i in range(num_slots):
            angle = i * (2 * PI / num_slots)
            # Polar to Cartesian conversion
            x = slot_distance * np.cos(angle)
            y = slot_distance * np.sin(angle)
            pos = np.array([x, y, 0])
            slot_positions.append(pos)
            slot = Circle(radius=0.25, color=GREY_B, stroke_width=2)
            slot.move_to(pos)
            slots.add(slot)
        centrifuge_group = VGroup(rotor, slots, center_mech)
        # 3. Test Tubes (Imbalanced placement)
        # Placing them at indices 0, 1, and 5 (clearly not symmetrical)
        tube_indices = [0, 1, 5]
        tubes = VGroup()
        for idx in tube_indices:
            # Inner fluid look
            tube_fill = Circle(radius=0.2, fill_color=WHITE, fill_opacity=0.5, stroke_width=0)
            tube_fill.move_to(slot_positions[idx])
            tubes.add(tube_fill)
        # 4. Error Text
        error_text = Text("Err 01", font="Monospace", weight=BOLD).scale(2)
        error_text.set_color(RED)
        error_text.move_to(ORIGIN)
        # Add a background box to make text readable over the rotor
        text_bg = Rectangle(width=4, height=1.5, color=BLACK, fill_opacity=0.8, stroke_width=0)
        error_group = VGroup(text_bg, error_text)
        # ANIMATION SEQUENCE
        # 0s - 2.0s: Intro - Rotor appears
        self.play(
            DrawBorderThenFill(rotor),
            Create(center_mech),
            run_time=1.5
        )
        self.play(FadeIn(slots, scale=0.9), run_time=0.5)
        # 2.0s - 3.5s: "Stop right there!" - Tubes appear
        self.play(FadeIn(tubes, scale=1.5), run_time=1.0)
        self.wait(0.5)
        # 3.5s - 4.5s: "Scream Error 1" - Alarm Trigger
        # Tubes turn bright RED to indicate danger
        self.play(
            tubes.animate.set_color(RED).set_opacity(1),
            run_time=0.2
        )
        # Flash effect to simulate alarm light
        self.play(
            Flash(tubes[0], color=RED, flash_radius=0.5),
            Flash(tubes[1], color=RED, flash_radius=0.5),
            Flash(tubes[2], color=RED, flash_radius=0.5),
            FadeIn(error_group, shift=UP * 0.2),
            run_time=0.8
        )
        # 4.5s - 9.86s: "Imbalance alarm... loading wrong" - Glitch and Pulse
        # Simulate a glitch/alarm loop for the remaining duration
        # Total remaining: ~5.36 seconds
        for _ in range(5):
            # Pulse the tubes
            self.play(
                tubes.animate.scale(1.1).set_opacity(0.8),
                error_text.animate.set_color(RED_A),
                run_time=0.4,
                rate_func=there_and_back
            )
            # Glitch effect on text (rapid shift/color change)
            # Glitch 1
            self.play(
                error_text.animate.shift(RIGHT * 0.05).set_color(RED_E),
                run_time=0.1
            )
            # Glitch 2 (Restore)
            self.play(
                error_text.animate.move_to(ORIGIN).set_color(RED),
                run_time=0.1
            )
            # Slight pause between pulses
            self.wait(0.4)
        # Final resolve (fade slightly)
        self.play(FadeOut(error_group), run_time=0.36)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 9.86
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
