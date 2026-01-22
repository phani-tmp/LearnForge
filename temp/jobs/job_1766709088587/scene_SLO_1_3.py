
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
        
        # --- PREMIUM STYLE CONFIG ---
        self.camera.background_color = "#0f172a" # Dark Slate (SaaS Look)
        Text.set_default(font="Arial", color=WHITE) # Sans-Serif Default
        
        # Style Constants (Available to AI)
        PRIMARY = "#3b82f6"   # Vibrant Blue
        SECONDARY = "#10b981" # Emerald Green
        ACCENT = "#8b5cf6"    # Violet
        TEXT_COLOR = "#f8fafc" # Off-white

        
        # Main Content
        # Scene 1: The Magic Cloud - Part 3
        # Narration: "The cloud is not the same everywhere. It is thicker in the middle and thinner on the edges. The thickest parts show us where the particle is most likely hiding."
        # Setup the cloud using a particle system (Dot Cloud)
        # We generate points using a Gaussian distribution to simulate probability density
        cloud_dots = VGroup()
        # Use numpy for random distribution (standard in Manim environment)
        # 800 particles, centered at 0, spread (scale) of 1.2
        points = np.random.normal(loc=0, scale=1.2, size=(800, 3))
        points[:, 2] = 0  # Flatten to 2D
        for point in points:
            # Calculate distance for opacity gradient
            dist = np.linalg.norm(point)
            # Higher opacity in center, fading out to edges
            # Formula creates a soft bell-curve fade
            opacity = max(0.05, 0.7 * np.exp(-dist**2 / 3))
            dot = Dot(radius=0.07, color=BLUE)
            dot.move_to(point)
            dot.set_opacity(opacity)
            cloud_dots.add(dot)
        # Add a background glow and a bright core
        cloud_glow = Dot(radius=3.5, color=BLUE_E).set_opacity(0.1)
        cloud_core = Dot(radius=0.6, color=BLUE_A).set_opacity(0.3)
        magic_cloud = VGroup(cloud_glow, cloud_dots, cloud_core)
        # Create Labels
        thick_text = Text("Thicker Center", font_size=24, color=WHITE).to_edge(UP, buff=2)
        thin_text = Text("Thinner Edges", font_size=24, color=GREY_B).to_edge(DOWN, buff=2)
        # Create 'You are here' Pin Icon
        # Composite shape: Circle + Triangle
        pin_head = Circle(radius=0.25, color=RED, fill_opacity=1).set_stroke(color=WHITE, width=2)
        pin_tip = Triangle(color=RED, fill_opacity=1).set_stroke(width=0)
        pin_tip.scale(0.3).rotate(PI).next_to(pin_head, DOWN, buff=-0.15)
        pin_dot = Dot(radius=0.08, color=BLACK).move_to(pin_head.get_center())
        pin_icon = VGroup(pin_head, pin_tip, pin_dot)
        pin_label = Text("You are here", font_size=20, color=WHITE).next_to(pin_icon, UP, buff=0.1)
        full_pin = VGroup(pin_icon, pin_label)
        # Align pin so the tip points exactly to the target
        # Shift group so pin_tip bottom is at local origin
        full_pin.shift(ORIGIN - pin_tip.get_bottom())
        # Move to starting position (off-center)
        full_pin.move_to(UR * 3)
        # Math Label for Probability Density
        # "Probability proportional to psi squared"
        math_label = Text(r"P \propto |\psi|^2", color=YELLOW, font_size=36)
        math_label.to_corner(UL)
        # --- Animation Sequence (approx 9.86s) ---
        # 1. Reveal the Cloud (2.5s)
        self.play(
            FadeIn(magic_cloud, scale=0.8),
            run_time=2.5
        )
        # 2. Highlight Center Density (2.0s)
        # "It is thicker in the middle..."
        self.play(
            Write(thick_text),
            magic_cloud.animate.scale(1.1),
            run_time=1.0
        )
        self.play(
            magic_cloud.animate.scale(1/1.1),
            run_time=1.0
        )
        # 3. Highlight Edge Wispiness (2.0s)
        # "...and thinner on the edges."
        self.play(
            FadeOut(thick_text),
            Write(thin_text),
            # Slight expansion to show edges
            magic_cloud.animate.scale(1.05).set_opacity(0.8), 
            run_time=2.0
        )
        # 4. Pin Drop (2.0s)
        # "The thickest parts show us where the particle is most likely hiding."
        self.play(
            FadeOut(thin_text),
            magic_cloud.animate.scale(1/1.05).set_opacity(1),
            full_pin.animate.move_to(ORIGIN), # Tip lands on center
            run_time=2.0
        )
        # 5. Conclusion/Math (1.36s)
        # Emphasize the finding
        self.play(
            full_pin.animate.shift(UP * 0.2), # Bob up
            Write(math_label),
            run_time=0.8
        )
        self.play(
            full_pin.animate.shift(DOWN * 0.2), # Bob down
            run_time=0.56
        )
        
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
