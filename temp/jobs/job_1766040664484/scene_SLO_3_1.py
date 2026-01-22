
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
        # Scene 3: Ensuring Equal Sample Mass - Part 1
        # 1. Setup Background (Sterile Lab Environment)
        # Using a dark grey-blue to simulate a dim lab setting, allowing red glow to pop.
        background = Rectangle(
            width=16, 
            height=9, 
            fill_color="#1a1c20", 
            fill_opacity=1, 
            stroke_width=0
        )
        self.add(background)
        # 2. Create the Centrifuge Rotor (Top-Down View)
        rotor_radius = 2.8
        slot_radius = 0.25
        rotor_center = ORIGIN
        # Main rotor body
        rotor_body = Circle(radius=3.2, color=GREY_C, stroke_width=4)
        rotor_body.set_fill(GREY_E, opacity=0.5)
        # Inner hub
        rotor_hub = Circle(radius=0.6, color=GREY_B, fill_opacity=1, fill_color="#222222")
        rotor_hub_detail = Circle(radius=0.2, color=GREY_A, stroke_width=2)
        # 24 Slots
        slots = VGroup()
        for i in range(24):
            angle = i * (2 * PI / 24)
            # Convert polar to cartesian
            x = rotor_radius * np.cos(angle)
            y = rotor_radius * np.sin(angle)
            slot = Circle(radius=slot_radius, color=GREY_B, stroke_width=2)
            slot.move_to(np.array([x, y, 0]))
            slots.add(slot)
        rotor_group = VGroup(rotor_body, rotor_hub, rotor_hub_detail, slots)
        # Animation: Fade in the rotor
        self.play(
            FadeIn(rotor_group, scale=0.9),
            run_time=2.0
        )
        # 3. Place Test Tubes (Random/Asymmetrical)
        # We choose indices that create a clear imbalance (clustered in one quadrant)
        # Indices: 0 (Right), 3 (45 deg), 7 (105 deg)
        tube_indices = [0, 3, 7]
        tubes = VGroup()
        force_arrows = VGroup() # To visually represent the uneven forces
        for idx in tube_indices:
            target_slot = slots[idx]
            # The Tube (Top down view)
            tube = Circle(radius=slot_radius - 0.05, fill_color=TEAL, fill_opacity=0.9, stroke_width=0)
            tube.move_to(target_slot.get_center())
            tubes.add(tube)
            # Force Arrow (Visualizing the strain)
            # Vector points outward from center through slot
            direction = target_slot.get_center() - ORIGIN
            normalized_dir = direction / np.linalg.norm(direction)
            arrow_start = target_slot.get_center()
            arrow_end = arrow_start + (normalized_dir * 0.8)
            arrow = Arrow(start=arrow_start, end=arrow_end, color=RED, buff=0, stroke_width=3, max_tip_length_to_length_ratio=0.3)
            force_arrows.add(arrow)
        # Animation: Tubes appear
        self.play(
            FadeIn(tubes, scale=0.5),
            run_time=1.5
        )
        # Narration sync: "Placing sample tubes randomly..."
        # Show the uneven forces briefly before the error
        self.play(
            GrowArrow(force_arrows[0]),
            GrowArrow(force_arrows[1]),
            GrowArrow(force_arrows[2]),
            run_time=1.0
        )
        # 4. Simulate Imbalance (Wobble)
        # Group everything to rotate/shake
        centrifuge_assembly = VGroup(rotor_group, tubes, force_arrows)
        # Quick spin up then shake
        self.play(
            Rotate(centrifuge_assembly, angle=PI/2, rate_func=rush_into),
            run_time=1.5
        )
        # Wiggle to show physical stress
        self.play(
            Wiggle(centrifuge_assembly, scale_value=1.05, rotation_angle=0.05 * PI, n_wiggles=6),
            run_time=1.5
        )
        # 5. Error State
        # Create Error Text
        error_text = Text("Err 01", font_size=96, color=RED, weight=BOLD)
        error_text.move_to(ORIGIN)
        # Create a darkening overlay for contrast
        dark_overlay = Rectangle(width=16, height=9, fill_color=BLACK, fill_opacity=0.8)
        # Animation: Critical Failure
        # Tubes turn red, forces disappear, overlay fades in, text writes
        self.play(
            FadeOut(force_arrows),
            tubes.animate.set_color(RED),
            rotor_group.animate.set_color(RED_E), # Tint rotor red
            FadeIn(dark_overlay),
            Write(error_text),
            run_time=1.5
        )
        # 6. Pulsing Error Message
        # Narration sync: "...can damage the machine."
        # Pulse the text and the tubes to emphasize alarm
        for _ in range(2):
            self.play(
                Indicate(error_text, color=RED_A, scale_factor=1.2),
                tubes.animate.set_opacity(1),
                run_time=1.0
            )
            self.play(
                tubes.animate.set_opacity(0.5), # Dim tubes slightly between pulses
                run_time=0.5
            )
        # Final wait to fill time budget (Target ~13.6s)
        # Current time approx: 2 + 1.5 + 1 + 1.5 + 1.5 + 1.5 + 3 = 12s
        self.wait(1.6)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.604
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
