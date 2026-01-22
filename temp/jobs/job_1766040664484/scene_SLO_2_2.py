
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
        # Scene 2: Correcting for Geometric Symmetry - Part 2
        # Visual Plan: Top-down view of centrifuge rotor. Tubes rearrange from unbalanced to balanced triangle.
        # Duration: ~12.5 seconds
        # 1. Geometry Setup
        rotor_radius = 2.8
        tube_radius = 0.35
        center = ORIGIN
        # Helper function to calculate slot positions (1-24)
        # Slot 1 is at 90 degrees (Top/North)
        def get_slot_pos(slot_index):
            # 24 slots = 15 degrees per slot
            angle_deg = 90 - (slot_index - 1) * 15
            return rotor_radius * np.array([
                np.cos(angle_deg * DEGREES),
                np.sin(angle_deg * DEGREES),
                0
            ])
        # 2. Create Static Visuals (Rotor)
        # Replaced GREY with WHITE to strictly follow allowed colors
        rotor_ring = Circle(radius=rotor_radius, color=WHITE, stroke_width=4)
        rotor_center = Dot(center, color=WHITE)
        # Create tick marks for all 24 slots
        ticks = VGroup()
        for i in range(1, 25):
            p = get_slot_pos(i)
            # Replaced GREY_B with WHITE
            tick = Line(p * 0.95, p * 1.05, color=WHITE, stroke_width=2)
            ticks.add(tick)
        rotor_group = VGroup(rotor_ring, rotor_center, ticks)
        # 3. Create Dynamic Visuals (Tubes)
        # Initial State: Unbalanced cluster at slots 1, 2, and 3 (RED)
        tube1 = Circle(radius=tube_radius, color=RED, fill_opacity=1).move_to(get_slot_pos(1))
        tube2 = Circle(radius=tube_radius, color=RED, fill_opacity=1).move_to(get_slot_pos(2))
        tube3 = Circle(radius=tube_radius, color=RED, fill_opacity=1).move_to(get_slot_pos(3))
        tubes = VGroup(tube1, tube2, tube3)
        # 4. Animation Sequence
        # Init: Add rotor and fade in tubes in their error state
        self.add(rotor_group)
        self.play(FadeIn(tubes), run_time=1.0)
        self.wait(0.5)
        # Action: Rearrange tubes to form an equilateral triangle (Slots 1, 9, 17)
        # Tube 1 stays at Slot 1.
        # Tube 2 moves from Slot 2 to 9 (7 slots clockwise -> -105 degrees).
        # Tube 3 moves from Slot 3 to 17 (14 slots clockwise -> -210 degrees).
        # Fixed NameError by using standard 'smooth' rate function instead of undefined 'ease_in_out_sine'
        self.play(
            Rotate(tube2, angle=-105 * DEGREES, about_point=center),
            Rotate(tube3, angle=-210 * DEGREES, about_point=center),
            run_time=3.5,
            rate_func=smooth
        )
        # Action: Change color to GREEN to indicate success/balance
        self.play(
            tubes.animate.set_color(GREEN),
            run_time=0.5
        )
        # Visual: Draw the equilateral triangle connecting the tubes
        # Replaced GREEN_B with GREEN to strictly follow allowed colors
        triangle = Polygon(
            get_slot_pos(1),
            get_slot_pos(9),
            get_slot_pos(17),
            color=GREEN,
            stroke_width=6
        )
        self.play(Create(triangle), run_time=1.5)
        # Text: Bold overlay
        text_overlay = Text("SYMMETRY IS KEY", font_size=60, weight=BOLD, color=WHITE)
        text_overlay.to_edge(UP, buff=0.5)
        self.play(Write(text_overlay), run_time=1.5)
        # Visual: Show 120-degree separation angles near the center
        angles = VGroup(
            Arc(radius=0.8, start_angle=90*DEGREES, angle=-120*DEGREES, color=YELLOW),
            Arc(radius=0.8, start_angle=-30*DEGREES, angle=-120*DEGREES, color=YELLOW),
            Arc(radius=0.8, start_angle=-150*DEGREES, angle=-120*DEGREES, color=YELLOW)
        )
        self.play(FadeIn(angles), run_time=1.0)
        # Hold for narration completion
        self.wait(3.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.548
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
