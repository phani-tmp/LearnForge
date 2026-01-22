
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
        # Setup the main elements
        rotor_radius = 3.0
        track_radius = 2.2
        tube_radius = 0.4
        # Create the rotor background
        rotor_body = Circle(radius=rotor_radius, color=GREY_C, fill_opacity=0.2).set_z_index(0)
        rotor_center = Dot(ORIGIN, color=GREY_A, radius=0.2).set_z_index(1)
        rotor_track = DashedVMobject(Circle(radius=track_radius, color=GREY_B)).set_z_index(0)
        # Create the "Error" indicator text (Starting state)
        error_text = Text("Err 01", font="Arial", color=RED).move_to(ORIGIN).shift(DOWN * 0.8).scale(0.8)
        # Define Tube Creation Helper
        def create_tube(angle_deg, color=RED):
            # Convert degrees to radians for position
            theta = angle_deg * DEGREES
            pos = np.array([track_radius * np.cos(theta), track_radius * np.sin(theta), 0])
            tube = Circle(radius=tube_radius, color=WHITE, fill_color=color, fill_opacity=1, stroke_width=2)
            tube.move_to(pos)
            # Add a label or detail to make it look like a tube top
            # FIX: Use interpolate_color to darken instead of .darker() which is missing on ManimColor objects
            darker_c = interpolate_color(color, BLACK, 0.5)
            inner = Circle(radius=tube_radius * 0.6, color=darker_c, stroke_width=1)
            inner.move_to(pos)
            return VGroup(tube, inner)
        # Initial "Imbalanced" State (Clustered together)
        # Angles: 0 degrees, 45 degrees, 90 degrees
        tube1 = create_tube(0, RED)
        tube2 = create_tube(45, RED)
        tube3 = create_tube(90, RED)
        tubes_group = VGroup(tube1, tube2, tube3).set_z_index(2)
        # Add initial objects to scene
        self.add(rotor_body, rotor_center, rotor_track, tubes_group, error_text)
        self.wait(1)
        # NARRATION: "You need to think in geometry. Watch the correction here."
        # Animation 1: Slide tubes to Equilateral positions (0, 120, 240 degrees)
        # Target Angles: 90 (Top), 210 (Left Bottom), 330 (Right Bottom)
        # We calculate the rotation angle needed for each tube relative to ORIGIN
        # Tube 1 (0 -> 90): +90 degrees
        # Tube 2 (45 -> 210): +165 degrees
        # Tube 3 (90 -> 330): +240 degrees
        self.play(
            Rotate(tube1, angle=90*DEGREES, about_point=ORIGIN),
            Rotate(tube2, angle=165*DEGREES, about_point=ORIGIN),
            Rotate(tube3, angle=240*DEGREES, about_point=ORIGIN),
            FadeOut(error_text),
            run_time=3,
            rate_func=smooth
        )
        # NARRATION: "We slide the tubes into a perfect 120-degree triangle."
        # Animation 2: Color Change Red -> Green
        # We need to target the parts of the VGroup.
        # tube[0] is the outer circle, tube[1] is the inner detail.
        # Define target colors
        safe_color = GREEN
        safe_inner = GREEN_E
        self.play(
            tube1[0].animate.set_fill(safe_color),
            tube1[1].animate.set_color(safe_inner),
            tube2[0].animate.set_fill(safe_color),
            tube2[1].animate.set_color(safe_inner),
            tube3[0].animate.set_fill(safe_color),
            tube3[1].animate.set_color(safe_inner),
            run_time=1.5
        )
        # NARRATION: "When the spacing is equal, the force is distributed evenly."
        # Animation 3: Draw the Golden Geometry Lines
        # Calculate exact center positions of tubes after rotation
        pos1 = tube1.get_center()
        pos2 = tube2.get_center()
        pos3 = tube3.get_center()
        # Create lines connecting centers
        line1 = Line(pos1, pos2, color=YELLOW)
        line2 = Line(pos2, pos3, color=YELLOW)
        line3 = Line(pos3, pos1, color=YELLOW)
        geometry_lines = VGroup(line1, line2, line3)
        self.play(Create(geometry_lines), run_time=2)
        # NARRATION: "Green light means you are safe to spin."
        # Animation 4: Text Overlay "SYMMETRY IS KEY"
        symmetry_text = Text("SYMMETRY IS KEY", font="Arial", weight=BOLD, color=YELLOW)
        symmetry_text.scale(1.2).to_edge(UP)
        # FIX: Replace BackgroundRect with a manual Rectangle to avoid NameError
        bg_rect = Rectangle(
            width=symmetry_text.width + 0.4, 
            height=symmetry_text.height + 0.2, 
            color=BLACK, 
            fill_color=BLACK, 
            fill_opacity=0.7,
            stroke_width=0
        )
        bg_rect.move_to(symmetry_text)
        self.play(
            FadeIn(bg_rect),
            Write(symmetry_text),
            geometry_lines.animate.set_stroke(width=6).set_opacity(0.8), # Pulse the triangle
            run_time=2
        )
        # Final hold to match duration
        self.wait(4.824)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.324
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
