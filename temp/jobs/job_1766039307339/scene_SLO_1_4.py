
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
        # 1. Camera and Scene Setup
        # Angled view to show depth of the centrifuge
        self.set_camera_orientation(phi=60 * DEGREES, theta=-45 * DEGREES)
        # 2. Build 3D Centrifuge Components
        # Main Body (Outer Shell)
        body = Cylinder(radius=3.0, height=1.5, direction=UP, fill_color=GREY, fill_opacity=1)
        body.move_to(DOWN * 0.75)
        # Rotor (Inner Chamber)
        rotor = Cylinder(radius=2.2, height=1.0, direction=UP, fill_color=DARK_GREY, fill_opacity=1)
        rotor.move_to(DOWN * 0.3)
        # Sample Tubes (Blue, Balanced Configuration)
        tubes = VGroup()
        # Place 4 tubes symmetrically (0, 90, 180, 270 degrees)
        for angle in [0, 90, 180, 270]:
            tube = Cylinder(radius=0.3, height=0.7, direction=UP, fill_color=BLUE, fill_opacity=1)
            # Calculate position: radius * (cos, sin)
            offset = 1.4 * (RIGHT * np.cos(angle * DEGREES) + UP * np.sin(angle * DEGREES))
            tube.move_to(rotor.get_center() + offset + UP * 0.2)
            tubes.add(tube)
        rotor_group = VGroup(rotor, tubes)
        # Rotor Lid (Starts suspended in the air)
        lid = Cylinder(radius=2.3, height=0.15, direction=UP, fill_color=BLACK, fill_opacity=0.9)
        lid.move_to(UP * 3.5) # Initial high position
        # Status Indicator (Red Light + Error Text)
        status_light = Sphere(radius=0.25, fill_color=RED)
        # Position light on the "front-right" of the body relative to camera
        status_light.move_to(body.get_center() + RIGHT * 2.5 + DOWN * 0.5 + UP * 0.5)
        # "Err 01" Text - Oriented to face the camera in 3D space
        err_text = Text("Err 01", font_size=32, color=RED, weight=BOLD)
        err_text.rotate(90 * DEGREES, axis=RIGHT) # Stand upright
        err_text.rotate(-45 * DEGREES, axis=UP)   # Face camera
        err_text.next_to(status_light, UP, buff=0.2)
        # Add static elements to scene
        self.add(body, rotor_group, status_light, err_text, lid)
        # 3. Animation Sequence (~13.4s total)
        # Initial pause for narration start
        self.wait(1)
        # Action 1: Lid Lowers onto Rotor
        # Narration: "Once your mass and symmetry are
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.364
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
