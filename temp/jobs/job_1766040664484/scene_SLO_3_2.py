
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
        # Setup geometric parameters for the rotor
        rotor_radius = 2.8
        slot_radius = 0.35
        num_slots = 12
        # 1. Create the Rotor Background
        rotor_circle = Circle(radius=rotor_radius, color=GREY, stroke_width=4)
        center_pivot = Dot(ORIGIN, color=WHITE)
        # Generate slot positions (12 positions, index 0 at 12 o'clock/UP)
        slot_positions = []
        slots_group = VGroup()
        for i in range(num_slots):
            # Angle calculation: Start at 90 degrees (UP) and go clockwise
            angle_rad = (90 - i * (360 / num_slots)) * DEGREES
            # Position vector
            pos = np.array([
                (rotor_radius - 0.5) * np.cos(angle_rad),
                (rotor_radius - 0.5) * np.sin(angle_rad),
                0
            ])
            slot_positions.append(pos)
            # Visual slot
            slot = Circle(radius=slot_radius, color=GREY_B, stroke_width=2)
            slot.move_to(pos)
            slots_group.add(slot)
        rotor_assembly = VGroup(rotor_circle, center_pivot, slots_group)
        # 2. Initial State: Unbalanced Tubes (RED)
        # Placing tubes at indices 0, 1, and 3 (Clustered, not symmetric)
        initial_indices = [0, 1, 3]
        tubes = VGroup()
        for idx in initial_indices:
            tube = Circle(radius=slot_radius - 0.05, color=RED, fill_opacity=0.8)
            tube.set_fill(RED)
            tube.move_to(slot_positions[idx])
            tubes.add(tube)
        # Add elements to scene
        self.play(FadeIn(rotor_assembly), FadeIn(tubes), run_time=1.5)
        self.wait(0.5)
        # 3. Animation: Sliding to Symmetry
        # Target indices: 0, 4, 8 (Equilateral triangle spacing)
        # Tube 0 stays put. Tube 1 moves to 4. Tube 2 (originally at 3) moves to 8.
        # Calculate rotation angles required for the specific tubes
        # Each slot is 30 degrees. 
        # Tube 1 (index 1) -> index 4 = 3 slots CW = -90 degrees
        # Tube 2 (index 3) -> index 8 = 5 slots CW = -150 degrees
        tube_to_move_1 = tubes[1]
        tube_to_move_2 = tubes[2]
        self.play(
            Rotate(tube_to_move_1, angle=-90*DEGREES, about_point=ORIGIN),
            Rotate(tube_to_move_2, angle=-150*DEGREES, about_point=ORIGIN),
            run_time=3.5,
            rate_func=smooth
        )
        # 4. Visualizing Geometry (The Triangle and Lines)
        # Define the new positions after rotation
        balanced_indices = [0, 4, 8]
        balanced_points = [slot_positions[i] for i in balanced_indices]
        # Create lines from center
        radial_lines = VGroup()
        for point in balanced_points:
            line = Line(ORIGIN, point, color=YELLOW, stroke_width=3, stroke_opacity=0.7)
            radial_lines.add(line)
        # Create the connecting triangle
        triangle_lines = VGroup(
            Line(balanced_points[0], balanced_points[1], color=YELLOW),
            Line(balanced_points[1], balanced_points[2], color=YELLOW),
            Line(balanced_points[2], balanced_points[0], color=YELLOW)
        )
        self.play(
            Create(radial_lines),
            Create(triangle_lines),
            run_time=2.0
        )
        # 5. Validation and Text Overlay
        # Transformation: Red Tubes -> Green Tubes
        green_tubes = VGroup()
        for tube in tubes:
            new_tube = tube.copy()
            new_tube.set_color(GREEN)
            new_tube.set_fill(GREEN, opacity=1.0) # Bright green
            green_tubes.add(new_tube)
        # Text elements
        main_text = Text("SYMMETRY IS KEY", font_size=48, weight=BOLD, color=GREEN)
        main_text.to_edge(UP)
        angle_label = Text("120° Spacing", font_size=24, color=YELLOW)
        # Position label near the center, slightly offset
        angle_label.next_to(center_pivot, DR, buff=0.2)
        self.play(
            ReplacementTransform(tubes, green_tubes),
            Write(main_text),
            FadeIn(angle_label),
            run_time=2.0
        )
        # Flash the triangle to emphasize the structure
        self.play(
            triangle_lines.animate.set_stroke(width=6, opacity=1).set_color(GREEN_A),
            rate_func=there_and_back,
            run_time=1.0
        )
        # 6. Final Wait to match duration
        # Total used: 1.5 + 0.5 + 3.5 + 2.0 + 2.0 + 1.0 = 10.5s
        # Target: ~13.676s -> Need ~3.176s wait
        self.wait(3.176)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.676
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
