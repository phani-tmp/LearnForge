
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
        # Scene 2: Symmetry Is Key - The 120-Degree Triangle Correction - Part 1
        # 1. SETUP & GEOMETRY
        # Define rotor parameters
        rotor_radius = 3.0
        slot_radius = 0.25
        num_slots = 24
        angle_step = 2 * PI / num_slots
        # Function to get position of a specific slot index (0 is top/UP)
        def get_slot_pos(index):
            # Start at PI/2 (UP), move clockwise
            theta = PI / 2 - (index * angle_step)
            return np.array([
                rotor_radius * np.cos(theta),
                rotor_radius * np.sin(theta),
                0
            ])
        # Create the main rotor body
        rotor_body = Circle(radius=rotor_radius + 0.5, color=GREY_D, fill_opacity=0.2).set_stroke(width=4)
        center_hub = Circle(radius=0.5, color=GREY_B, fill_opacity=0.5)
        # Create the 24 slots
        slots = VGroup()
        for i in range(num_slots):
            pos = get_slot_pos(i)
            # Using small circles for slots
            slot = Circle(radius=slot_radius, color=GREY_B, stroke_width=2)
            slot.move_to(pos)
            slots.add(slot)
        rotor_group = VGroup(rotor_body, center_hub, slots)
        # 2. INTRO ANIMATION (0s - 2s)
        # Fade in the lab equipment
        self.play(FadeIn(rotor_group), run_time=1.5)
        # 3. UNBALANCED STATE (2s - 6s)
        # Create 3 tubes in random/unbalanced positions (e.g., indices 0, 4, 13)
        # Note: Unbalanced means the center of mass is not at the geometric center
        unbalanced_indices = [0, 4, 13]
        tubes = VGroup()
        tube_colors = [BLUE, BLUE, BLUE]
        for i, idx in enumerate(unbalanced_indices):
            t = Circle(radius=slot_radius - 0.05, color=tube_colors[i], fill_opacity=1)
            t.move_to(get_slot_pos(idx))
            tubes.add(t)
        self.play(Create(tubes), run_time=1.0)
        # Error Alert
        error_text = Text("Err 01", color=RED, font_size=48, weight="BOLD").move_to(ORIGIN)
        error_ring = Circle(radius=rotor_radius + 0.8, color=RED, stroke_width=8)
        self.play(
            FadeIn(error_text, scale=1.2),
            FadeIn(error_ring),
            rotor_group.animate.set_color(RED_E), # Tint rotor red to show alarm
            run_time=0.5
        )
        # Simulate flashing alarm
        self.play(
            error_text.animate.set_opacity(0.2),
            error_ring.animate.set_opacity(0.2),
            run_time=0.5
        )
        self.play(
            error_text.animate.set_opacity(1),
            error_ring.animate.set_opacity(1),
            run_time=0.5
        )
        # Narration context: "If your rotor looks like this..."
        # Add label for "Unbalanced"
        unbalanced_label = Text("UNBALANCED FORCE", color=RED_B, font_size=32).next_to(rotor_body, DOWN)
        self.play(Write(unbalanced_label), run_time=1.0)
        self.wait(1.0)
        # 4. TRANSITION TO SYMMETRY (6s - 11s)
        # Narration: "The fix is simple geometry..."
        # Clean up error state
        self.play(
            FadeOut(error_text),
            FadeOut(error_ring),
            FadeOut(unbalanced_label),
            rotor_group.animate.set_color(GREY_D), # Reset rotor color
            run_time=1.0
        )
        # Define balanced positions: Indices 0, 8, 16 (0, 120 deg, 240 deg)
        # Tube 0 stays at 0.
        # Tube 1 (was at 4) moves to 8.
        # Tube 2 (was at 13) moves to 16.
        balanced_indices = [0, 8, 16]
        target_positions = [get_slot_pos(idx) for idx in balanced_indices]
        # Create a VGroup for the target state to transform into?
        # Better to animate individual tubes sliding to new homes.
        # We use MoveAlongPath for a nice arc, or just direct movement.
        # Let's use direct movement with a path_arc to simulate sliding around the ring.
        # Calculate angles for movement
        # Tube 1: Index 4 to 8. Clockwise movement.
        # Tube 2: Index 13 to 16. Clockwise movement.
        tube_0 = tubes[0] # Stays put
        tube_1 = tubes[1] # Moves
        tube_2 = tubes[2] # Moves
        # Create an arc path for tube 1 (from index 4 to 8)
        # Start angle: PI/2 - (4 * step). End angle: PI/2 - (8 * step)
        start_angle_1 = PI/2 - (4 * angle_step)
        angle_diff_1 = -4 * angle_step # Move 4 slots clockwise (negative angle)
        path_1 = Arc(
            radius=rotor_radius, 
            start_angle=start_angle_1, 
            angle=angle_diff_1,
            arc_center=ORIGIN
        )
        # Create an arc path for tube 2 (from index 13 to 16)
        start_angle_2 = PI/2 - (13 * angle_step)
        angle_diff_2 = -3 * angle_step # Move 3 slots clockwise
        path_2 = Arc(
            radius=rotor_radius, 
            start_angle=start_angle_2, 
            angle=angle_diff_2,
            arc_center=ORIGIN
        )
        # Animate the slide
        self.play(
            MoveAlongPath(tube_1, path_1),
            MoveAlongPath(tube_2, path_2),
            run_time=2.0,
            rate_func=smooth
        )
        # 5. SYMMETRY HIGHLIGHT (11s - 15.9s)
        # Now in positions 0, 8, 16.
        # Draw the triangle connecting them
        p0 = get_slot_pos(0)
        p1 = get_slot_pos(8)
        p2 = get_slot_pos(16)
        triangle = Polygon(p0, p1, p2, color=GREEN, stroke_width=6)
        triangle.set_fill(GREEN, opacity=0.1)
        # Text overlay
        success_text = Text("SYMMETRY IS KEY", color=GREEN, font_size=48, weight="BOLD").move_to(ORIGIN)
        angle_text = Text("120° Separation", color=WHITE, font_size=24).next_to(triangle, UP, buff=0.1)
        # Highlight ring
        success_ring = Circle(radius=rotor_radius + 0.2, color=GREEN, stroke_width=6)
        self.play(
            Create(triangle),
            FadeIn(success_text),
            FadeIn(success_ring),
            run_time=1.5
        )
        # Show angles
        # Draw small arcs at center to show 120 degrees
        # Angle 1: 90 deg to -30 deg (0 to 8)
        # Angle 2: -30 deg to -150 deg (8 to 16)
        # Angle 3: -150 deg to 90 deg (16 to 0)
        angle_arc_1 = Arc(radius=0.8, start_angle=PI/2, angle=-2*PI/3, color=YELLOW)
        angle_arc_2 = Arc(radius=0.8, start_angle=PI/2 - 2*PI/3, angle=-2*PI/3, color=YELLOW)
        angle_arc_3 = Arc(radius=0.8, start_angle=PI/2 - 4*PI/3, angle=-2*PI/3, color=YELLOW)
        angle_label = Text("120°", font_size=20, color=YELLOW).move_to(angle_arc_1.point_from_proportion(0.5) * 1.5)
        self.play(
            Create(angle_arc_1),
            Create(angle_arc_2),
            Create(angle_arc_3),
            Write(angle_label),
            # Fade out the big text to clean up for the angle visual
            success_text.animate.scale(0.5).to_edge(DOWN),
            run_time=2.0
        )
        # Final hold to fill time
        self.wait(1.4)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.908
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
