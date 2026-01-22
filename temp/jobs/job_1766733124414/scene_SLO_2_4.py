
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
        # SETUP: The Expert Grid (Representing 671B Parameters)
        # ---------------------------------------------------------
        # Create a grid of dots representing the "Experts"
        # Using 8 rows x 12 columns to represent the pool
        rows, cols = 8, 12
        experts = VGroup()
        for i in range(rows):
            for j in range(cols):
                dot = Dot(radius=0.06, color=GREY_D)
                # Position grid slightly to the right
                dot.move_to(np.array([j * 0.5 - 2, i * 0.5 - 1.75, 0])) 
                experts.add(dot)
        # Center the grid vertically
        experts.move_to(RIGHT * 2)
        # Labels
        expert_pool_label = Text("Expert Pool (671B Params)", font_size=24, color=GREY_B)
        expert_pool_label.next_to(experts, UP, buff=0.5)
        # ---------------------------------------------------------
        # ANIMATION 1: Intro "Routed Experts" (0s - 3s)
        # ---------------------------------------------------------
        # Narration: "Then, we have the 'Routed Experts.'..."
        self.play(
            FadeIn(experts, lag_ratio=0.05),
            Write(expert_pool_label),
            run_time=2.5,
            rate_func=smooth
        )
        self.wait(0.5)
        # ---------------------------------------------------------
        # ANIMATION 2: Token 'Code' Processing (3s - 9s)
        # ---------------------------------------------------------
        # Narration: "For specific tasks—like coding Python..."
        # Token creation
        token_code = Text("Code", font_size=32, color=BLUE_A)
        token_code_box = SurroundingRectangle(token_code, color=BLUE, buff=0.15, corner_radius=0.1)
        token_group_1 = VGroup(token_code, token_code_box)
        token_group_1.move_to(LEFT * 5)
        # Move token to "Router" position (Left of grid)
        router_pos = LEFT * 2
        self.play(
            token_group_1.animate.move_to(router_pos),
            run_time=1.5,
            rate_func=smooth
        )
        # Select specific "Experts" for Code (Blue)
        # Manually selecting a scattered subset to represent "Specialists"
        code_indices = [0, 5, 12, 18, 22, 35, 41, 55, 62, 77, 83, 91]
        active_experts_code = VGroup()
        routing_lines_code = VGroup()
        for index in code_indices:
            target_expert = experts[index]
            active_experts_code.add(target_expert)
            # Create line from token to expert
            line = Line(
                start=token_group_1.get_right(),
                end=target_expert.get_center(),
                stroke_width=1,
                stroke_opacity=0.6,
                color=BLUE
            )
            routing_lines_code.add(line)
        # Animate Routing lines and highlighting experts
        self.play(
            Create(routing_lines_code, lag_ratio=0.1),
            run_time=1.5,
            rate_func=linear
        )
        self.play(
            active_experts_code.animate.scale(1.5).set_color(BLUE),
            run_time=0.5,
            rate_func=smooth
        )
        self.wait(1.5) # Absorb the "coding python" narration
        # Reset for next token
        self.play(
            FadeOut(token_group_1),
            FadeOut(routing_lines_code),
            active_experts_code.animate.scale(1/1.5).set_color(GREY_D),
            run_time=1.0,
            rate_func=smooth
        )
        # ---------------------------------------------------------
        # ANIMATION 3: Token 'History' Processing (9s - 15s)
        # ---------------------------------------------------------
        # Narration: "...or solving a calculus problem—the model dynamically picks..."
        # Token creation
        token_hist = Text("History", font_size=32, color=RED_A)
        token_hist_box = SurroundingRectangle(token_hist, color=RED, buff=0.15, corner_radius=0.1)
        token_group_2 = VGroup(token_hist, token_hist_box)
        token_group_2.move_to(LEFT * 5)
        # Move token to Router
        self.play(
            token_group_2.animate.move_to(router_pos),
            run_time=1.5,
            rate_func=smooth
        )
        # Select DIFFERENT "Experts" for History (Red)
        # Ensuring disjoint set from code_indices mostly
        hist_indices = [2, 9, 15, 28, 33, 47, 51, 68, 72, 85, 89, 94]
        active_experts_hist = VGroup()
        routing_lines_hist = VGroup()
        for index in hist_indices:
            target_expert = experts[index]
            active_experts_hist.add(target_expert)
            line = Line(
                start=token_group_2.get_right(),
                end=target_expert.get_center(),
                stroke_width=1,
                stroke_opacity=0.6,
                color=RED
            )
            routing_lines_hist.add(line)
        # Animate Routing
        self.play(
            Create(routing_lines_hist, lag_ratio=0.1),
            run_time=1.5,
            rate_func=linear
        )
        self.play(
            active_experts_hist.animate.scale(1.5).set_color(RED),
            run_time=0.5,
            rate_func=smooth
        )
        self.wait(1.5)
        # ---------------------------------------------------------
        # ANIMATION 4: Stats Overlay (15s - 20s)
        # ---------------------------------------------------------
        # Narration: "Out of 671 billion parameters, only about 37 billion..."
        # MathTex for the stats
        stats_eq = MathTex(
            r"\mathbf{37B}", r"\text{ Activated}", r"\ / \ ", r"\mathbf{671B}", r"\text{ Total}"
        )
        stats_eq.set_color_by_tex(r"37B", YELLOW)
        stats_eq.set_color_by_tex(r"671B", WHITE)
        stats_eq.scale(1.2)
        stats_eq.to_edge(DOWN, buff=1.0)
        # Add background rectangle for readability
        stats_bg = SurroundingRectangleangle(stats_eq, color=BLACK, fill_opacity=0.8, buff=0.2)
        stats_group = VGroup(stats_bg, stats_eq)
        self.play(
            FadeIn(stats_group, shift=UP),
            run_time=1.5,
            rate_func=smooth
        )
        # Emphasize the active experts (Surgical Precision)
        # Pulse the red experts while stats are shown
        self.play(
            active_experts_hist.animate.scale(1.2).set_color(YELLOW),
            Flash(stats_eq[0], color=YELLOW, line_length=0.2),
            run_time=1.0
        )
        self.play(
            active_experts_hist.animate.scale(1/1.2).set_color(RED),
            run_time=1.0
        )
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 19.916
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
