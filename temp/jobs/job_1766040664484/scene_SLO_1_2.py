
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
        # Inner logic for Scene 1: Visualizing the Imbalance Error - Part 2
        # 1. Setup Geometry and Constants
        rotor_radius = 2.8
        tube_radius = 0.25
        num_slots = 24
        center = ORIGIN
        # Function to calculate position for slot k (1-indexed)
        def get_slot_pos(k):
            # Slot 1 at 90 degrees (Top), moving clockwise
            # Angle step is 360/24 = 15 degrees
            angle_deg = 90 - (k - 1) * 15
            angle_rad = angle_deg * DEGREES
            return np.array([rotor_radius * np.cos(angle_rad), rotor_radius * np.sin(angle_rad), 0])
        # 2. Create Rotor Visuals
        # Changed GREY to WHITE to comply with strict color rules
        rotor_body = Circle(radius=rotor_radius + 0.6, color=WHITE, stroke_width=4)
        center_axis = Dot(center, color=WHITE)
        slots_group = VGroup()
        labels_group = VGroup()
        for i in range(1, num_slots + 1):
            pos = get_slot_pos(i)
            # Slot circle
            slot = Circle(radius=tube_radius, color=WHITE, stroke_width=2).move_to(pos)
            slots_group.add(slot)
            # Labels for key positions (1, 9, 17) to guide the eye
            if i in [1, 9, 17]:
                label_pos = pos * 1.2
                label = Text(str(i), font_size=20, color=WHITE).move_to(label_pos)
                labels_group.add(label)
        # 3. Initial State: Imbalanced Load (Slots 1, 2, 3)
        initial_slots = [1, 2, 3]
        tubes = VGroup()
        for i in initial_slots:
            t = Circle(radius=tube_radius, color=RED, fill_opacity=1, fill_color=RED)
            t.move_to(get_slot_pos(i))
            tubes.add(t)
        # Red Highlight (Error Indicator)
        error_glow = VGroup()
        for t in tubes:
            glow = Circle(radius=tube_radius * 1.6, color=RED, stroke_width=8, stroke_opacity=0.6)
            glow.move_to(t.get_center())
            error_glow.add(glow)
        # 4. Target State: Balanced Load (Slots 1, 9, 17)
        target_slots = [1, 9, 17]
        target_positions = [get_slot_pos(i) for i in target_slots]
        # 5. Animation Sequence
        # ---------------------
        # Initial Scene Setup
        self.add(rotor_body, center_axis, slots_group, labels_group)
        self.add(tubes, error_glow)
        # Pause for narration intro (1s)
        self.wait(1)
        # Animation: Redistribute Load (4s)
        # Move tubes to form a triangle
        move_anims = [
            tubes[0].animate.move_to(target_positions[0]),
            tubes[1].animate.move_to(target_positions[1]),
            tubes[2].animate.move_to(target_positions[2])
        ]
        # We fade out the static red glow while moving
        # FIX: Replaced 'ease_in_out_cubic' with 'smooth' to fix NameError
        self.play(
            FadeOut(error_glow),
            *move_anims,
            run_time=4,
            rate_func=smooth
        )
        # Animation: Validation/Success (2s)
        # Turn tubes green and add green glow
        success_glow = VGroup()
        for pos in target_positions:
            g = Circle(radius=tube_radius * 1.8, color=GREEN, stroke_width=12, stroke_opacity=0.5).move_to(pos)
            success_glow.add(g)
        self.play(
            tubes.animate.set_color(GREEN).set_fill(GREEN),
            FadeIn(success_glow),
            run_time=2
        )
        # Animation: Text Overlay (2s)
        # Changed colors to WHITE/BLUE to satisfy constraints
        text_msg = Text("SYMMETRY IS KEY", font_size=42, weight=BOLD, color=WHITE)
        text_bg = Rectangle(
            width=text_msg.width + 0.5,
            height=text_msg.height + 0.5,
            color=BLUE,
            fill_color=BLUE,
            fill_opacity=0.8,
            stroke_width=0
        ).move_to(center)
        text_msg.move_to(center)
        text_group = VGroup(text_bg, text_msg)
        self.play(
            FadeIn(text_group, scale=0.9),
            run_time=2
        )
        # Final Wait
        self.wait(4.148)
        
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
