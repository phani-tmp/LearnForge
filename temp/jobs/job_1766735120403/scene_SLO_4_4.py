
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
                # Inner logic for Scene 4: Multi-Token Prediction - Part 4
        # Setup standard elements
        background_color = BLACK
        node_color = TEAL
        stream_blue = BLUE
        stream_gold = GOLD
        feedback_color = GREEN
        # 1. VISUALIZATION OF NEURAL NODE
        # Abstract representation of the MTP module
        core_radius = 1.2
        node_circle = Circle(radius=core_radius, color=WHITE, stroke_width=2).set_fill(color=GREY_E, opacity=0.5)
        node_core = Circle(radius=core_radius * 0.4, color=node_color, fill_opacity=0.8).set_stroke(width=0)
        node_glow = node_core.copy().set_opacity(0.3).scale(1.5)
        mtp_label = MathTex(r"\text{MTP}", font_size=24).move_to(node_core)
        neural_node = VGroup(node_circle, node_glow, node_core, mtp_label).move_to(LEFT * 1.5)
        # 2. INPUT STREAMS
        # Blue stream: Previous Representation (h_{t-1})
        # Gold stream: Current Token Embedding (E_t)
        # Define paths
        start_blue = LEFT * 6 + UP * 2.5
        start_gold = LEFT * 6 + DOWN * 2.5
        end_point = neural_node.get_left()
        path_blue = Line(start_blue, end_point, color=stream_blue, stroke_opacity=0.5)
        path_gold = Line(start_gold, end_point, color=stream_gold, stroke_opacity=0.5)
        # Labels for inputs
        label_prev = MathTex(r"h_{t-1}", color=stream_blue).next_to(start_blue, UP)
        label_curr = MathTex(r"E_t", color=stream_gold).next_to(start_gold, DOWN)
        label_desc_1 = Text("Previous Rep", font_size=20, color=stream_blue).next_to(label_prev, RIGHT)
        label_desc_2 = Text("Token Emb", font_size=20, color=stream_gold).next_to(label_curr, RIGHT)
        # Particles for flow animation
        # We create VGroups of small dots to represent the "stream"
        blue_particles = VGroup(*[Dot(radius=0.08, color=stream_blue) for _ in range(5)])
        gold_particles = VGroup(*[Dot(radius=0.08, color=stream_gold) for _ in range(5)])
        # Arrange them initially at start
        blue_particles.arrange(RIGHT, buff=0.2).move_to(start_blue)
        gold_particles.arrange(RIGHT, buff=0.2).move_to(start_gold)
        # 3. OUTPUT & TRAJECTORY
        # Output beam
        output_start = neural_node.get_right()
        output_end = RIGHT * 5
        output_beam = Arrow(output_start, output_end, color=WHITE, buff=0.1, stroke_width=4)
        output_label = MathTex(r"\hat{y}_{t+1...t+n}", color=WHITE).next_to(output_beam, UP)
        trajectory_curve = DashedVMobject(
            FunctionGraph(lambda x: 0.5 * np.sin(x), x_range=[0, 4], color=YELLOW).move_to(output_beam.get_center() + UP*0.5)
        )
        trajectory_text = Text("Trajectory", font_size=24, color=YELLOW).next_to(trajectory_curve, UP, buff=0.1)
        # 4. FEEDBACK SIGNALS (Dense Checkmarks)
        # Create a grid of checkmarks to fill the background
        checkmarks = VGroup()
        for x in range(-6, 7, 2):
            for y in range(-3, 4, 1):
                if abs(x) < 2 and abs(y) < 1.5: continue # Don't cover the node
                cm = MathTex(r"\checkmark", color=feedback_color, font_size=36).move_to([x + random.uniform(-0.5, 0.5), y + random.uniform(-0.5, 0.5), 0])
                checkmarks.add(cm)
        # ANIMATION SEQUENCE
        # Setup (0s - 2s)
        self.play(
            FadeIn(neural_node, scale=0.8),
            Create(path_blue),
            Create(path_gold),
            run_time=1.5
        )
        self.wait(0.5)
        # Streams entering (2s - 8s)
        self.play(
            Write(label_prev), Write(label_desc_1),
            Write(label_curr), Write(label_desc_2),
            run_time=1.5
        )
        # Animate particles moving into the core
        self.play(
            MoveAlongPath(blue_particles, path_blue, rate_func=linear),
            MoveAlongPath(gold_particles, path_gold, rate_func=linear),
            run_time=3.5
        )
        # Merging & Processing (8s - 14s)
        # Flash the core as they hit
        self.play(
            FadeOut(blue_particles),
            FadeOut(gold_particles),
            node_core.animate.set_color(WHITE),
            node_glow.animate.scale(1.2).set_opacity(0.6),
            run_time=0.5
        )
        self.play(
            node_core.animate.set_color(node_color),
            node_glow.animate.scale(1/1.2).set_opacity(0.3),
            run_time=0.5
        )
        # Show "Pre-planning" text
        pre_plan_text = Text("Pre-planning", font_size=32, color=YELLOW).next_to(neural_node, UP, buff=0.5)
        combine_eq = MathTex(r"h_{new} = f(h_{t-1}, E_t)", font_size=24).next_to(neural_node, DOWN, buff=0.5)
        self.play(Write(pre_plan_text), Write(combine_eq), run_time=2.0)
        self.wait(2.0)
        # Output & Trajectory (14s - 19s)
        self.play(GrowArrow(output_beam), run_time=1.5)
        self.play(
            Create(trajectory_curve),
            FadeIn(trajectory_text),
            Write(output_label),
            run_time=2.5
        )
        # Dense Feedback Signals (19s - 23.42s)
        # Randomly popping in checkmarks
        dense_signal_text = Text("Dense Training Signal", font_size=40, color=GREEN).to_edge(DOWN)
        self.play(Write(dense_signal_text), run_time=1.0)
        # Animate checkmarks appearing in a ripple or random fashion
        self.play(
            LaggedStart(
                *[FadeIn(cm, scale=0.5) for cm in checkmarks],
                lag_ratio=0.05
            ),
            run_time=3.0,
            rate_func=linear
        )
        self.wait(0.42)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 23.42
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
