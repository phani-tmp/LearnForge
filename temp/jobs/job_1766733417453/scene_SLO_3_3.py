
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
                # 1. VISUAL SETUP
        # --- Input Vectors (Left) ---
        # Representing large Key and Value matrices (Data-heavy)
        k_color = BLUE
        v_color = ORANGE
        def create_matrix_visual(label, color, height=3, width=1):
            # Outer box
            rect = Rectangle(height=height, width=width, color=color, fill_color=color, fill_opacity=0.2)
            # Grid lines to represent data rows
            lines = VGroup()
            for i in range(1, 6):
                y = -height/2 + i * (height/6)
                lines.add(Line(rect.get_left() + UP*y, rect.get_right() + UP*y, color=color, stroke_opacity=0.5))
            # Label
            tex = MathTex(label, color=color, font_size=40).next_to(rect, UP)
            return VGroup(rect, lines, tex)
        # Position inputs on the left
        k_group = create_matrix_visual(r"\mathbf{K}", k_color).move_to(LEFT * 5 + UP * 1.6)
        v_group = create_matrix_visual(r"\mathbf{V}", v_color).move_to(LEFT * 5 + DOWN * 1.6)
        inputs = VGroup(k_group, v_group)
        # --- The Funnel (Center) ---
        # Trapezoid shape representing W_down
        funnel_color = GREY
        # Points defining a horizontal trapezoid narrowing to the right
        funnel_points = [
            [-2, 2.8, 0],  # Top Left
            [1, 0.6, 0],   # Top Right (Narrow)
            [1, -0.6, 0],  # Bottom Right (Narrow)
            [-2, -2.8, 0]  # Bottom Left
        ]
        funnel = Polygon(*funnel_points, color=WHITE, fill_color=GREY_E, fill_opacity=0.8, stroke_width=2)
        funnel_label = Text("Down-Projection", font_size=24, color=WHITE).next_to(funnel, UP, buff=0.2)
        funnel_math = MathTex(r"W_{down}", color=TEAL).move_to(funnel.get_center())
        funnel_group = VGroup(funnel, funnel_label, funnel_math)
        # --- The Latent Vector (Right) ---
        # A concentrated beam/vector (c_KV)
        latent_color = YELLOW
        # Represents the compressed latent vector
        c_kv_rect = Rectangle(height=1.2, width=3.5, color=latent_color, fill_color=latent_color, fill_opacity=0.3)
        c_kv_rect.next_to(funnel, RIGHT, buff=0)
        # Add internal structure (lines) to look like a vector
        c_kv_lines = VGroup(*[
            Line(c_kv_rect.get_left() + UP*y, c_kv_rect.get_right() + UP*y, color=YELLOW_A, stroke_opacity=0.6)
            for y in np.linspace(-0.4, 0.4, 3)
        ])
        c_kv_label = MathTex(r"\mathbf{c}_{KV}", color=latent_color).next_to(c_kv_rect, UP)
        c_kv_desc = Text("Latent Vector", font_size=20, color=GREY_B).next_to(c_kv_label, UP, buff=0.1)
        latent_group = VGroup(c_kv_rect, c_kv_lines, c_kv_label, c_kv_desc)
        latent_group.set_opacity(0) # Initially hidden
        # 2. ANIMATION TIMELINE (Target ~26s)
        # [0-4s] Intro Inputs: "Keys and Values are large vectors"
        self.play(
            FadeIn(k_group, shift=RIGHT),
            FadeIn(v_group, shift=RIGHT),
            run_time=2.5,
            rate_func=smooth
        )
        self.wait(1.5)
        # [4-8s] Intro Funnel: "Pass through Down-Projection... think of a funnel"
        self.play(
            DrawBorderThenFill(funnel),
            Write(funnel_label),
            FadeIn(funnel_math),
            run_time=2.5
        )
        self.wait(1.5)
        # [8-20s] Flow Simulation: "Squeezes wide vectors into low-rank latent vector"
        # Reveal output container first
        self.play(
            FadeIn(latent_group, shift=RIGHT),
            run_time=1.5
        )
        # Create stream particles
        stream_anims = []
        num_particles = 25
        for i in range(num_particles):
            # Alternate source: K or V
            is_k = (i % 2 == 0)
            source_grp = k_group if is_k else v_group
            p_color = k_color if is_k else v_color
            # Create a small data chunk
            particle = Rectangle(height=0.15, width=0.4, color=p_color, fill_color=p_color, fill_opacity=0.9)
            # Start position: random Y inside the source box
            # source_grp[0] is the rect
            y_min = source_grp[0].get_bottom()[1] + 0.2
            y_max = source_grp[0].get_top()[1] - 0.2
            start_y = np.random.uniform(y_min, y_max)
            particle.move_to(LEFT * 4.5 + UP * start_y)
            # Ensure particle is behind text but in front of funnel fill
            particle.z_index = 1
            funnel.z_index = 0
            funnel_math.z_index = 2
            self.add(particle)
            # Animation: Move to funnel tip (Right side of funnel) and shrink
            target_point = funnel.get_right() + LEFT*0.2 # Slight overlap
            # Duration randomized for organic flow
            run_t = 3.0 + np.random.uniform(-0.5, 0.5)
            # The particle shrinks and fades as it 'compresses' into the latent vector
            stream_anims.append(
                Transform(
                    particle,
                    Rectangle(height=0.01, width=0.01, color=YELLOW).move_to(target_point).set_opacity(0),
                    rate_func=linear,
                    run_time=run_t
                )
            )
        # Play the flow animation combined with pulsing output
        # LaggedStart creates the "stream" effect
        self.play(
            LaggedStart(*stream_anims, lag_ratio=0.08),
            # Wiggle the output to show
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.156
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
