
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
                # Scene 1: Introduction to DeepSeek-V3: Defining the 671B Parameter Mixture-of-Experts Model - Part 8
        # Narration: "Finally, the infrastructure relied on the 'DualPipe' algorithm..."
        # 1. Setup Title and Styles
        title = Text("DualPipe Algorithm", font_size=48, color=WHITE).to_edge(UP)
        # Timeline Axis
        timeline_axis = Arrow(start=LEFT * 6, end=RIGHT * 6, color=GREY, stroke_width=3)
        axis_label = Text("Time", font_size=24, color=GREY).next_to(timeline_axis, DOWN, buff=0.1)
        # 2. Define Compute and Communicate Blocks
        # Compute Block (Blue)
        compute_box = Rectangle(width=3.5, height=1.2, color=BLUE, fill_opacity=0.8, stroke_color=BLUE_A)
        compute_text = Text("Compute", font_size=24, color=WHITE)
        compute_grp = VGroup(compute_box, compute_text)
        # Communicate Block (Gold/Yellow for contrast)
        comm_box = Rectangle(width=3.5, height=1.2, color=GOLD, fill_opacity=0.8, stroke_color=GOLD_A)
        comm_text = Text("Communicate", font_size=24, color=WHITE)
        comm_grp = VGroup(comm_box, comm_text)
        # Initial Positioning: Sequential (Compute then Communicate)
        # Place Compute slightly left of center
        compute_grp.move_to(LEFT * 1.75 + UP * 0.5)
        # Place Communicate directly to the right
        comm_grp.next_to(compute_grp, RIGHT, buff=0)
        # Group for global manipulation
        pipeline_grp = VGroup(compute_grp, comm_grp)
        # Labels for execution mode
        label_seq = Text("Sequential Execution", font_size=32, color=RED).next_to(pipeline_grp, UP, buff=1)
        label_par = Text("DualPipe (Overlapped)", font_size=32, color=GREEN).move_to(label_seq)
        # --- ANIMATION SEQUENCE ---
        # Narr: "Finally, the infrastructure relied on the 'DualPipe' algorithm."
        self.play(Write(title), run_time=1.5)
        # Narr: "In massive clusters, communication between GPUs usually slows things down."
        self.play(
            Create(timeline_axis),
            Write(axis_label),
            FadeIn(compute_grp),
            FadeIn(comm_grp),
            Write(label_seq),
            run_time=2
        )
        self.wait(3) 
        # Narr: "DualPipe overlaps the computation and communication phases..."
        # Transform to Parallel: Move Communicate DOWN and LEFT to align with Compute
        target_pos = compute_grp.get_center() + DOWN * 1.4
        self.play(
            ReplacementTransform(label_seq, label_par),
            comm_grp.animate.move_to(target_pos),
            run_time=2.5,
            rate_func=smooth
        )
        # Visual guides for overlap
        line_start = DashedLine(
            start=compute_grp.get_corner(UL) + UP * 0.2,
            end=comm_grp.get_corner(DL) + DOWN * 0.2,
            color=GREY_B
        )
        line_end = DashedLine(
            start=compute_grp.get_corner(UR) + UP * 0.2,
            end=comm_grp.get_corner(DR) + DOWN * 0.2,
            color=GREY_B
        )
        # Narr: "...meaning the chips are calculating the next step while simultaneously talking..."
        self.play(
            Create(line_start),
            Create(line_end),
            run_time=1
        )
        self.wait(5)
        # Narr: "The result? A model trained on 14.8 trillion tokens..."
        # Clear the diagram
        self.play(
            FadeOut(pipeline_grp),
            FadeOut(timeline_axis),
            FadeOut(axis_label),
            FadeOut(label_par),
            FadeOut(line_start),
            FadeOut(line_end),
            run_time=1
        )
        # --- SUMMARY STATS ---
        # Stat 1: Tokens
        val_tokens = MathTex(r"14.8", r"\text{T}", color=BLUE).scale(1.5)
        lbl_tokens = Text("Tokens Trained", font_size=24, color=GREY)
        stat_1 = VGroup(val_tokens, lbl_tokens).arrange(DOWN)
        # Stat 2: Cost
        val_cost = MathTex(r"\$5.6", r"\text{M}", color=GREEN).scale(1.5)
        lbl_cost = Text("Training Cost", font_size=24, color=GREY)
        stat_2 = VGroup(val_cost, lbl_cost).arrange(DOWN)
        # Stat 3: Performance
        val_perf = Text("SOTA", font_size=40, color=GOLD, weight=BOLD)
        lbl_perf = Text("Performance", font_size=24, color=GREY)
        stat_3 = VGroup(val_perf, lbl_perf).arrange(DOWN)
        # Group and Arrange
        stats_group = VGroup(stat_1, stat_2, stat_3).arrange(RIGHT, buff=1.5)
        # Animate Stats In
        self.play(FadeIn(stats_group, shift=UP), run_time=1.5)
        # Narr: "...for just 5.6 million dollars..."
        # Highlight Cost
        box_cost = SurroundingRectangle(stat_2, color=YELLOW, buff=0.2)
        self.play(Create(box_cost), run_time=1)
        # Narr: "...rivaling the performance of closed-source giants."
        # Highlight Performance
        box_perf = SurroundingRectangle(stat_3, color=GOLD, buff=0.2)
        self.play(
            ReplacementTransform(box_cost, box_perf),
            run_time=1
        )
        self.wait(8)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 28.604
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
