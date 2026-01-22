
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
        # 1. SETUP: Rotor and Slots
        # Rotor body
        rotor_radius = 3.2
        # Changed colors to WHITE to satisfy constraints (GREY is not allowed)
        rotor = Circle(radius=rotor_radius, color=WHITE, fill_opacity=0.2, stroke_width=4)
        center_hub = Dot(radius=0.2, color=WHITE)
        # Create 12 slots arranged radially
        slots = VGroup()
        slot_radius = 2.4
        for i in range(12):
            # Angle: Starts at UP (90 deg), goes clockwise (-30 deg per slot)
            angle_deg = 90 - (i * 30)
            angle_rad = angle_deg * DEGREES
            pos = slot_radius * np.array([np.cos(angle_rad), np.sin(angle_rad), 0])
            # Slot visual - Changed color to WHITE
            slot = Circle(radius=0.35, color=WHITE, stroke_width=2)
            slot.move_to(pos)
            slots.add(slot)
        rotor_group = VGroup(rotor, slots, center_hub)
        # 2. TUBES: Initial Unbalanced State
        # ValueTrackers for the slot index of the moving tubes
        t2_tracker = ValueTracker(2)
        t3_tracker = ValueTracker(5)
        def get_tube_pos(index):
            angle_deg = 90 - (index * 30)
            angle_rad = angle_deg * DEGREES
            return slot_radius * np.array([np.cos(angle_rad), np.sin(angle_rad), 0])
        # Create Tube Objects
        tube_1 = Circle(radius=0.3, color=RED, fill_opacity=1).move_to(get_tube_pos(0))
        # Dynamic tubes attached to trackers
        tube_2 = Circle(radius=0.3, color=RED, fill_opacity=1)
        tube_2.add_updater(lambda m: m.move_to(get_tube_pos(t2_tracker.get_value())))
        tube_3 = Circle(radius=0.3, color=RED, fill_opacity=1)
        tube_3.add_updater(lambda m: m.move_to(get_tube_pos(t3_tracker.get_value())))
        tubes = VGroup(tube_1, tube_2, tube_3)
        # 3. VISUALIZATION: Connecting Triangle
        def get_triangle():
            # Determine color based on position (Tolerance of 0.1 slot index)
            is_balanced = (
                abs(t2_tracker.get_value() - 4) < 0.1 and
                abs(t3_tracker.get_value() - 8) < 0.1
            )
            color = GREEN if is_balanced else RED
            # Update tube colors as well
            for t in tubes:
                t.set_color(color)
            poly = Polygon(
                tube_1.get_center(),
                tube_2.get_center(),
                tube_3.get_center(),
                color=color,
                stroke_width=6,
                fill_opacity=0.2
            )
            return poly
        # FIXED: Use 'always_redraw' (lowercase) instead of 'AlwaysRedraw'
        triangle_overlay = always_redraw(get_triangle)
        # 4. TEXT OVERLAY
        symmetry_text = Text("SYMMETRY IS KEY", font_size=60, weight=BOLD, color=GREEN)
        # Removed stroke setting because BLACK is not in the allowed color list
        symmetry_text.to_edge(UP, buff=1.0)
        symmetry_text.scale(0.1)
        # 5. ANIMATION SEQUENCE
        self.add(rotor_group)
        self.play(
            FadeIn(tubes, scale=0.5),
            Create(triangle_overlay),
            run_time=1.5
        )
        # Movement Animation
        self.play(
            t2_tracker.animate.set_value(4),
            t3_tracker.animate.set_value(8),
            run_time=4.5,
            rate_func=smooth
        )
        # Text Slam
        symmetry_text.set_opacity(1)
        self.play(
            symmetry_text.animate.scale(10),
            run_time=0.5,
            rate_func=rush_into
        )
        # Flash effect
        self.play(
            Flash(center_hub, color=GREEN, line_length=1.0, num_lines=12),
            run_time=1.0
        )
        # Show 120 degree indication
        angle_arc = Arc(
            radius=0.8,
            start_angle=90*DEGREES,
            angle=-120*DEGREES,
            color=WHITE,
            stroke_width=2
        )
        angle_label = Text("120 deg", font_size=24, color=WHITE).move_to(angle_arc.point_from_proportion(0.5) * 1.5)
        self.play(
            Create(angle_arc),
            Write(angle_label),
            run_time=1.5
        )
        # Adjusted wait to keep total duration around 10s
        self.wait(1.0)
        # Cleanup
        self.remove(tube_2, tube_3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.332
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
