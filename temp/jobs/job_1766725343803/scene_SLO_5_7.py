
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
                # ---------------------------------------------------------
        # HELPER FUNCTIONS (Inner Logic)
        # ---------------------------------------------------------
        def create_gear(radius, color, num_teeth, inner_ratio=0.8):
            """Creates a gear using a Circle and radially placed Squares."""
            base = Circle(radius=radius, color=color, fill_opacity=0.5, fill_color=color)
            inner_hole = Circle(radius=radius * 0.3, color=BLACK, fill_opacity=1, fill_color=BLACK)
            teeth = VGroup()
            for i in range(num_teeth):
                angle = i * (2 * np.pi / num_teeth)
                tooth = Square(side_length=radius * (1 - inner_ratio) * 1.5)
                tooth.set_fill(color, opacity=1)
                tooth.set_stroke(width=0)
                # Position tooth on the edge
                tooth.move_to(
                    base.get_center() + 
                    np.array([np.cos(angle), np.sin(angle), 0]) * (radius * 0.95)
                )
                tooth.rotate(angle)
                teeth.add(tooth)
            # Decoration: Rim line
            rim = Circle(radius=radius*inner_ratio, color=WHITE, stroke_width=2, stroke_opacity=0.5)
            return VGroup(base, teeth, rim, inner_hole)
        # ---------------------------------------------------------
        # SCENE SETUP
        # ---------------------------------------------------------
        # 1. The GPU Chip Frame
        gpu_chip = RoundedRectangle(corner_radius=0.5, height=6.5, width=12, color=GREY)
        gpu_label = MathTex(r"\text{GPU Architecture}").to_edge(UP).scale(0.8)
        # 2. The Gears (Tensor Cores vs CUDA Core)
        # Tensor Cores: Small, Fast, Teal
        tc_gear_1 = create_gear(0.6, TEAL, 8).shift(DL * 1.5 + LEFT * 2)
        tc_gear_2 = create_gear(0.6, TEAL, 8).shift(DL * 1.5)
        tc_gear_3 = create_gear(0.6, TEAL, 8).shift(DL * 1.5 + RIGHT * 2)
        tensor_group = VGroup(tc_gear_1, tc_gear_2, tc_gear_3)
        tc_label = MathTex(r"\text{Tensor Cores (FP8)}", color=TEAL).scale(0.7)
        tc_label.next_to(tensor_group, DOWN)
        # CUDA Core: Large, Precise, Gold
        cuda_gear = create_gear(1.2, GOLD, 16).shift(UP * 1.5)
        cuda_label = MathTex(r"\text{CUDA Core (FP32)}", color=GOLD).scale(0.7)
        cuda_label.next_to(cuda_gear, UP)
        # 3. Data Stream Elements
        # A path representing the flow of calculation
        path_line = Line(LEFT * 6, RIGHT * 6, color=GREY_B).move_to(tensor_group.get_center())
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # INTRO: Setup the board (2s)
        self.play(
            Create(gpu_chip),
            Write(gpu_label),
            FadeIn(tensor_group),
            FadeIn(cuda_gear),
            run_time=2
        )
        self.play(
            Write(tc_label),
            Write(cuda_label),
            run_time=1
        )
        # CONTINUOUS ROTATION LOGIC
        # Tensor cores spin fast
        tensor_group.add_updater(lambda m, dt: m.rotate(-3 * dt)) # Fast rotation
        # CUDA core spins slow/precise
        cuda_gear.add_updater(lambda m, dt: m.rotate(-0.5 * dt)) # Slow rotation
        # PHASE 1: Fast Processing (FP8) (4s)
        # Create a stream of small bits passing through the Tensor Cores
        data_bits = VGroup(*[
            Square(side_length=0.15, color=WHITE, fill_opacity=0.8)
            for _ in range(15)
        ])
        # Arrange them initially off-screen left
        data_bits.arrange(RIGHT, buff=0.5)
        data_bits.move_to(path_line.get_start() + LEFT * 2)
        # Animate them moving through the fast gears
        self.play(
            MoveAlongPath(data_bits, path_line, rate_func=linear),
            run_time=4
        )
        # PHASE 2: The "Pit Stop" / Promotion (8s)
        # "Every 128 steps, they promote..."
        # A specific packet representing the accumulated sum
        packet = VGroup(
            Square(side_length=0.4, color=TEAL, fill_opacity=0.5),
            MathTex(r"\text{FP8}", font_size=20)
        ).move_to(tc_gear_2.get_center())
        # Packet appears at the Tensor Core level
        self.play(FadeIn(packet), run_time=0.5)
        # Path to CUDA core
        upward_path = Line(packet.get_center(), cuda_gear.get_center() + DOWN*0.5)
        # Narration: "Promote intermediate total..."
        self.play(
            packet.animate.move_to(cuda_gear.get_center()),
            run_time=1.5
        )
        # Transformation inside CUDA Core
        # Change appearance to look "High Precision" (Gold, Sharp)
        precise_packet = VGroup(
            Square(side_length=0.5, color=GOLD, fill_opacity=0.8),
            MathTex(r"\text{FP32}", font_size=24, color=BLACK)
        ).move_to(cuda_gear.get_center())
        # Mathematical operation visual
        math_op = MathTex(r"\sum", color=WHITE).scale(1.5).move_to(cuda_gear.get_center())
        # Narration: "Pit stop to correct the math..."
        self.play(
            ReplacementTransform(packet, precise_packet),
            run_time=1
        )
        self.play(
            FadeIn(math_op),
            cuda_gear.animate.scale(1.1), # Pulse effect
            run_time=0.5
        )
        self.play(
            cuda_gear.animate.scale(1/1.1),
            run_time=0.5
        )
        self.wait(1) # Time for "ensuring accuracy"
        # Remove sum symbol, prepare to return
        self.play(FadeOut(math_op), run_time=0.5)
        # PHASE 3: Return to Race (5s)
        # "Jumping back into the race"
        # Path back down
        downward_path = Line(cuda_gear.get_center(), tc_gear_3.get_center())
        self.play(
            MoveAlongPath(precise_packet, downward_path),
            run_time=1.5
        )
        # Convert back to stream flow (visualized as it re-joining the line)
        # It turns back to a standard looking packet but keeps the 'Gold' border to show it's corrected
        corrected_packet = VGroup(
            Square(side_length=0.3, color=GOLD, fill_opacity=0.5),
            MathTex(r"\text{FP8}", font_size=20)
        ).move_to(tc_gear_3.get_center())
        self.play(
            ReplacementTransform(precise_packet, corrected_packet),
            run_time=0.5
        )
        # Move off screen to the right
        exit_path = Line(tc_gear_3.get_center(), path_line.get_end())
        self.play(
            MoveAlongPath(corrected_packet, exit_path, rate_func=linear),
            run_time=2
        )
        # Cleanup updaters to stop animation cleanly
        tensor_group.clear_updaters()
        cuda_gear.clear_updaters()
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 21.068
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
