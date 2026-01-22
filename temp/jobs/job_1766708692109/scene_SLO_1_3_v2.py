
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
        # Scene: The Magic Hiding Cloud - Part 3
                # Duration: ~12.356 seconds
                # 1. Setup Objects
                # ----------------
                # The Schrödinger Equation (The Map)
                schrodinger_eq = MathTex(
                    r"i\hbar \frac{\partial}{\partial t}\Psi(x,t) = \hat{H}\Psi(x,t)"
                ).scale(0.8).to_edge(UP)
                subtitle_thick = Text("Thick Region = High Chance", font_size=24, color=GREEN).to_corner(UL).shift(DOWN * 1.5)
                subtitle_thin = Text("Thin Region = Low Chance", font_size=24, color=GREY).to_corner(UR).shift(DOWN * 1.5)
                # The Cloud (Electron Cloud representation)
                # We create a dense core and a sparse outer layer
                cloud_group = VGroup()
                core_dots = VGroup()
                outer_dots = VGroup()
                # Create dense center (High Probability)
                for _ in range(250):
                    # Gaussian distribution for clustering
                    point = np.random.normal(0, 0.5, 3) 
                    point[2] = 0 # Flatten to 2D
                    dot = Dot(point=point, radius=0.06, color=BLUE_D)
                    dot.set_opacity(0.8)
                    core_dots.add(dot)
                # Create sparse edges (Low Probability)
                for _ in range(100):
                    # Wider distribution
                    r = np.random.uniform(1.5, 3.5)
                    theta = np.random.uniform(0, 2 * np.pi)
                    point = np.array([r * np.cos(theta), r * np.sin(theta), 0])
                    dot = Dot(point=point, radius=0.04, color=BLUE_E)
                    dot.set_opacity(0.4)
                    outer_dots.add(dot)
                cloud_group.add(core_dots, outer_dots)
                cloud_group.move_to(DOWN * 0.5)
                # The Scanner (Magnifying Glass)
                glass = Circle(radius=1.2, color=WHITE, stroke_width=4)
                handle = Line(
                    start=glass.point_at_angle(315 * DEGREES),
                    end=glass.point_at_angle(315 * DEGREES) + DR * 1.0,
                    stroke_width=8,
                    color=GREY_B
                )
                scanner = VGroup(glass, handle)
                scanner.move_to(LEFT * 4) # Start off-screen or far left
                # 2. Animations
                # -------------
                # Phase 1: Intro Equation and Cloud (approx 3s)
                # Narration: "The Schrödinger Equation is just a map for this cloud."
                self.play(
                    Write(schrodinger_eq),
                    FadeIn(cloud_group),
                    run_time=2.5
                )
                self.wait(0.5)
                # Phase 2: Scanning the Center (High Chance) (approx 4.5s)
                # Narration: "It tells us that where the cloud is thick and dark, the ball is likely hiding there."
                target_pos_center = cloud_group.get_center()
                self.play(
                    scanner.animate.move_to(target_pos_center),
                    run_time=1.5
                )
                # Highlight effect: Core glows green, text appears
                self.play(
                    core_dots.animate.set_color(GREEN).set_opacity(1),
                    FadeIn(subtitle_thick),
                    Flash(target_pos_center, color=GREEN, line_length=0.2, num_lines=8),
                    run_time=2.0
                )
                self.wait(1.0)
                # Phase 3: Scanning the Edge (Low Chance) (approx 4.3s)
                # Narration: "Where the cloud is thin, the ball is probably not there."
                target_pos_edge = cloud_group.get_center() + RIGHT * 2.5
                # Return core to normal (optional, but keeps focus on scanner)
                # And move scanner to edge
                self.play(
                    core_dots.animate.set_color(BLUE_D).set_opacity(0.5),
                    FadeOut(subtitle_thick),
                    scanner.animate.move_to(target_pos_edge),
                    run_time=1.5
                )
                # Highlight effect: Outer dots fade to grey/invisible
                # We highlight the emptiness
                self.play(
                    outer_dots.animate.set_color(GREY).set_opacity(0.2),
                    FadeIn(subtitle_thin),
                    Wiggle(scanner, scale_value=1.1, rotation_angle=0.05 * TAU),
                    run_time=2.0
                )
                # Final pause to hit ~12.356s total
                self.wait(0.856)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
