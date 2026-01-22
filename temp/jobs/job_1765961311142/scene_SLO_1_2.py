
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
        # 1. DEFINE THE BLOCKS (Structural Engineering Elements)
        # The Backend: Heavy, solid, industrial blue block
        fastapi_block = Square(side_length=2, fill_opacity=1.0, fill_color=BLUE)
        fastapi_block.set_stroke(color=WHITE, width=1)
        fastapi_block.move_to(LEFT * 4)
        # Label for Backend
        fastapi_text = Text("FastAPI", font_size=24, weight="BOLD", color=WHITE)
        fastapi_text.next_to(fastapi_block, UP, buff=0.5)
        fastapi_group = VGroup(fastapi_block, fastapi_text)
        # The Frontend: Sleek, thin panel
        react_panel = Rectangle(width=0.4, height=2, fill_opacity=0.3, fill_color=GREEN)
        react_panel.set_stroke(color=GREEN, width=2)
        react_panel.move_to(RIGHT * 4)
        # Label for Frontend
        react_text = Text("React", font_size=24, weight="BOLD", color=GREEN)
        react_text.next_to(react_panel, UP, buff=0.5)
        react_group = VGroup(react_panel, react_text)
        # The Core: Glowing Crystal (Vector DB)
        core_crystal = Square(side_length=1.0, fill_color=YELLOW, fill_opacity=0.9)
        core_crystal.rotate(PI / 4)
        core_crystal.set_stroke(color=WHITE, width=2)
        core_crystal.move_to(UP * 3) # Start high above
        # Label for Core
        pinecone_text = Text("Pinecone", font_size=20, weight="BOLD", color=YELLOW)
        pinecone_text.next_to(core_crystal, UP, buff=0.2)
        core_group = VGroup(core_crystal, pinecone_text)
        # 2. ANIMATION SEQUENCE
        # Phase 1: Introduction of components
        self.play(
            FadeIn(fastapi_group, shift=RIGHT),
            FadeIn(react_group, shift=LEFT),
            run_time=2.0
        )
        # Phase 2: The Welding/Locking
        # Move them to collide/lock at the center
        self.play(
            fastapi_group.animate.move_to(LEFT * 1.0),
            react_group.animate.move_to(RIGHT * 0.2),
            run_time=2.0,
            rate_func=smooth
        )
        # Small shake to indicate "locking" impact
        # Fix: Replaced invalid .then_shift() with a wiggle rate_func animation
        combined_group = VGroup(fastapi_group, react_group)
        self.play(
            combined_group.animate.shift(RIGHT * 0.15),
            run_time=0.3,
            rate_func=wiggle
        )
        # Phase 3: The Drop
        # The core drops into the seam between them
        self.play(
            core_group.animate.move_to(UP * 1.5), # Sit on top/in middle
            run_time=1.5,
            rate_func=rush_into
        )
        # Phase 4: Data Pulses
        pulse_color = YELLOW
        # Create 3 pulses
        for i in range(3):
            # Create a circle at the core's position
            pulse = Circle(radius=0.5, fill_color=pulse_color, fill_opacity=0.5)
            pulse.set_stroke(width=0)
            pulse.move_to(core_crystal.get_center())
            # Animate expansion and fade out
            self.play(
                pulse.animate.scale(4).set_opacity(0),
                run_time=1.0,
                rate_func=linear
            )
            # Remove pulse object manually to ensure clean scene
            self.remove(pulse)
        # Hold final frame briefly
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.524
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
