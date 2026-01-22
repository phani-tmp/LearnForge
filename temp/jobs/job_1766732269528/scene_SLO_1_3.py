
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
                # --- CONFIGURATION ---
        # Color Palette
        COLOR_INPUT = WHITE
        COLOR_SHARED = TEAL
        COLOR_ROUTER = BLUE
        COLOR_EXPERT_INACTIVE = GREY_D
        COLOR_EXPERT_ACTIVE = YELLOW
        COLOR_PATH = GOLD
        # Timing constants (Total ~26.4s)
        T_SETUP = 2.0
        T_FLOW = 3.0
        T_SHARED = 5.0
        T_ROUTER_INTRO = 4.0
        T_SELECTION = 6.0
        T_CONCLUSION = 6.396
        # --- OBJECT CREATION ---
        # 1. Input Data
        input_label = MathTex(r"\mathbf{x}_{in}", color=COLOR_INPUT).scale(1.2)
        input_label.to_edge(LEFT, buff=1.0)
        # 2. Architecture Layout
        # Split Point
        split_point = input_label.get_right() + RIGHT * 1.5
        # Top Path: Shared Expert
        shared_box = Rectangle(height=1.5, width=2.5, color=COLOR_SHARED, fill_opacity=0.5)
        shared_box.move_to(split_point + UR * 2.0 + RIGHT * 1.5)
        shared_label = Text("Shared Expert", font_size=24, color=WHITE).move_to(shared_box.get_center())
        shared_math = MathTex(r"W_{shared}", color=WHITE).scale(0.8).next_to(shared_label, DOWN, buff=0.1)
        shared_group = VGroup(shared_box, shared_label, shared_math)
        # Bottom Path: Router & Routed Experts
        router_circle = Circle(radius=0.6, color=COLOR_ROUTER, fill_opacity=0.3)
        router_circle.move_to(split_point + DR * 2.0 + RIGHT * 0.5)
        router_label = Text("Router", font_size=20).move_to(router_circle.get_center())
        router_group = VGroup(router_circle, router_label)
        # Expert Grid (The "Routed" Experts)
        # Create a 4x2 grid of experts to the right of the router
        experts = VGroup()
        rows, cols = 2, 4
        for i in range(rows):
            for j in range(cols):
                expert = Rectangle(height=0.6, width=0.8, color=COLOR_EXPERT_INACTIVE, fill_opacity=0.2)
                # Positioning logic
                x_pos = router_circle.get_right()[0] + 1.5 + j * 1.0
                y_pos = router_circle.get_y() + (0.5 if i == 0 else -0.5) * 1.0
                expert.move_to([x_pos, y_pos, 0])
                experts.add(expert)
        experts_label = Text("Routed Experts", font_size=20, color=GREY_B).next_to(experts, UP, buff=0.2)
        # Paths (Lines)
        line_input = Line(input_label.get_right(), split_point, color=COLOR_INPUT)
        path_up = Line(split_point, [split_point[0], shared_box.get_center()[1], 0], color=COLOR_INPUT)
        path_up_connect = Line(path_up.get_end(), shared_box.get_left(), color=COLOR_INPUT)
        path_down = Line(split_point, [split_point[0], router_circle.get_center()[1], 0], color=COLOR_INPUT)
        path_down_connect = Line(path_down.get_end(), router_circle.get_left(), color=COLOR_INPUT)
        full_path_shared = VGroup(line_input, path_up, path_up_connect)
        full_path_routed = VGroup(path_down, path_down_connect)
        # --- ANIMATION SEQUENCE ---
        # 1. Setup & Intro (2s)
        self.play(Write(input_label), run_time=1)
        self.play(Create(line_input), run_time=1)
        # 2. Splitting the flow (3s)
        self.play(
            Create(path_up),
            Create(path_down),
            Create(path_up_connect),
            Create(path_down_connect),
            run_time=2,
            rate_func=linear
        )
        self.wait(1)
        # 3. Highlighting Shared Expert (5s)
        # "Some experts are 'shared'..."
        self.play(FadeIn(shared_group), run_time=1.5)
        # Make Shared Expert Glow permanently
        self.play(
            shared_box.animate.set_fill(COLOR_SHARED, opacity=0.8).set_stroke(width=6),
            Flash(shared_box, color=COLOR_SHARED, line_length=0.2, num_lines=8),
            run_time=1.5
        )
        # Visual cue that data is flowing into shared
        dot_shared = Dot(color=COLOR_PATH).move_to(input_label.get_right())
        self.play(
            MoveAlongPath(dot_shared, VGroup(line_input, path_up, path_up_connect)),
            run_time=2,
            rate_func=linear
        )
        # 4. Router & Grid Intro (4s)
        # "...others are 'routed' experts..."
        self.play(
            FadeIn(router_group),
            FadeIn(experts),
            Write(experts_label),
            run_time=2
        )
        # Data flows to router
        dot_router = Dot(color=COLOR_PATH).move_to(split_point)
        self.play(
            MoveAlongPath(dot_router, VGroup(path_down, path_down_connect)),
            run_time=2,
            rate_func=linear
        )
        # 5. Selection Mechanism (6s)
        # "...specialized for niche tasks."
        # Select specific experts (e.g., index 2 and 5)
        selected_indices = [2, 5]
        routing_lines = VGroup()
        for idx in selected_indices:
            target = experts[idx]
            line = Line(router_circle.get_right(), target.get_left(), color=COLOR_ROUTER)
            routing_lines.add(line)
        self.play(Create(routing_lines), run_time=1.5)
        # Activate selected experts
        animations = []
        for idx in selected_indices:
            animations.append(
                experts[idx].animate.set_color(COLOR_EXPERT_ACTIVE).set_fill(COLOR_EXPERT_ACTIVE, opacity=0.8)
            )
        self.play(*animations, run_time=1.5)
        # Add labels to active experts
        labels = VGroup()
        for idx in selected_indices:
            lbl = MathTex(r"E_{" + str(idx) + r"}", color=BLACK).scale(0.5).move_to(experts[idx].get_center())
            labels.add(lbl)
        self.play(Write(labels), run_time=1)
        self.wait(2)
        # 6. Conclusion / Synthesis (6.396s)
        # "Strong general foundation while calling in specialists..."
        # Show combination arrows converging to right
        output_point = experts.get_right() + RIGHT * 1.5
        arrow_shared_out = Arrow(shared_box.get_right(), output_point, color=COLOR_SHARED)
        arrows_routed_out = VGroup()
        for idx in selected_indices:
            arr = Arrow(experts[idx].get_right(), output_point, color=COLOR_EXPERT_ACTIVE)
            arrows_routed_out.add(arr)
        final_output = MathTex(r"\mathbf{y}_{out}", color=WHITE).scale(1.2).next_to(output_point, RIGHT)
        self.play(
            GrowArrow(arrow_shared_out),
            *[GrowArrow(a) for a in arrows_routed_out],
            run_time=2
        )
        self.play(Write(final_output), run_time=1)
        # Final pulse of the system
        self.play(
            shared_box.animate.set_stroke(width=2).set_fill(opacity=0.5),
            *[experts[i].animate.set_fill(opacity=0.2).set_color(COLOR_EXPERT_INACTIVE) for i in range(8) if i not in selected_indices],
            run_time=1
        )
        # Hold for remainder
        self.wait(2.396)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.396
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
