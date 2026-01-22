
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
                # Scene 3: Innovative Routing: The Auxiliary-Loss-Free Load Balancing Strategy - Part 2
        # 1. SETUP ROUTER AND EXPERTS
        router = Circle(radius=0.6, color=TEAL, fill_opacity=0.2).to_edge(LEFT, buff=1.5)
        router_label = MathTex(r"R").move_to(router.get_center())
        # Create Experts (Rectangles)
        expert_group = VGroup()
        for i in range(3):
            exp = Rectangle(height=1.2, width=1.0, color=BLUE, fill_opacity=0.1)
            expert_group.add(exp)
        expert_group.arrange(DOWN, buff=0.8).to_edge(RIGHT, buff=1.5)
        # Expert Labels
        labels = VGroup(
            MathTex(r"E_{best}", color=GOLD).scale(0.7).move_to(expert_group[0]),
            MathTex(r"E_{avg}", color=GREY).scale(0.7).move_to(expert_group[1]),
            MathTex(r"E_{weak}", color=MAROON).scale(0.7).move_to(expert_group[2])
        )
        # Initial Grouping
        routing_diagram = VGroup(router, router_label, expert_group, labels)
        self.play(FadeIn(routing_diagram))
        self.wait(1)
        # 2. ATTEMPT TO ROUTE TO BEST EXPERT
        token = Dot(radius=0.15, color=YELLOW).move_to(router.get_center())
        path_best = Line(router.get_right(), expert_group[0].get_left(), color=YELLOW_E)
        # Animate token moving towards best expert
        self.play(
            Create(path_best),
            MoveAlongPath(token, path_best, rate_func=linear),
            run_time=2
        )
        # 3. PENALTY FLASH (Auxiliary Loss)
        # Visualizing the "Fine"
        penalty_box = SurroundingRectangle(expert_group[0], color=RED, buff=0.1)
        penalty_text = MathTex(r"\text{Aux Loss Penalty!}", color=RED).next_to(expert_group[0], LEFT)
        penalty_flash = VGroup(penalty_box, penalty_text)
        self.play(
            FadeIn(penalty_flash),
            path_best.animate.set_color(RED),
            token.animate.set_color(RED),
            run_time=0.5
        )
        self.play(
            penalty_flash.animate.scale(1.1).set_opacity(0.8),
            rate_func=linear, 
            run_time=0.5
        )
        self.play(
            penalty_flash.animate.scale(1/1.1).set_opacity(1),
            rate_func=linear,
            run_time=0.5
        )
        # Token retreats/fails
        self.play(
            FadeOut(path_best),
            token.animate.move_to(router.get_center()).set_color(YELLOW),
            FadeOut(penalty_flash),
            run_time=1.5
        )
        # 4. REDIRECT TO WEAK EXPERT (Forced Balance)
        path_weak = Line(router.get_right(), expert_group[2].get_left(), color=GREEN)
        balance_text = MathTex(r"\text{Balance Satisfied}", color=GREEN).next_to(path_weak, UP).scale(0.8)
        self.play(
            Create(path_weak),
            MoveAlongPath(token, path_weak, rate_func=smooth),
            run_time=2
        )
        self.play(
            Write(balance_text),
            expert_group[2].animate.set_fill(GREEN, opacity=0.3),
            run_time=1
        )
        self.wait(1)
        # 5. GRAPH OVERLAY
        # Shift diagram to background/left
        full_diagram = VGroup(routing_diagram, token, path_weak, balance_text)
        self.play(
            full_diagram.animate.scale(0.6).to_corner(UL).set_opacity(0.3),
            run_time=1.5
        )
        # Draw Graph
        axes = Axes(
            x_range=[0, 10, 2],
            y_range=[0, 10, 2],
            x_length=6,
            y_length=4,
            axis_config={"color": WHITE},
            tips=False
        ).to_corner(DR).shift(LEFT*1 + UP*0.5)
        x_label = axes.get_x_axis_label(MathTex(r"\text{Aux Loss Strength}").scale(0.6))
        y_label = axes.get_y_axis_label(MathTex(r"\text{Metric}").scale(0.6))
        # Define functions for lines
        # Balance goes up (Good for fairness, bad for intelligence)
        graph_balance = axes.plot(lambda x: 2 + 0.7 * x, color=GREEN)
        label_balance = MathTex(r"\text{Load Balance}", color=GREEN).scale(0.6).next_to(graph_balance, UP)
        # Accuracy goes down (The trade-off)
        graph_accuracy = axes.plot(lambda x: 8 - 0.6 * x, color=RED)
        label_accuracy = MathTex(r"\text{Model Accuracy}", color=RED).scale(0.6).next_to(graph_accuracy, DOWN)
        self.play(Create(axes), Write(x_label), Write(y_label))
        self.play(
            Create(graph_balance),
            Write(label_balance),
            run_time=2,
            rate_func=linear
        )
        self.play(
            Create(graph_accuracy),
            Write(label_accuracy),
            run_time=2,
            rate_func=linear
        )
        # Highlight the divergence
        divergence_arrow = DoubleArrow(
            start=axes.c2p(8, 7.6), # Point on balance line
            end=axes.c2p(8, 3.2),   # Point on accuracy line
            buff=0,
            color=YELLOW
        )
        divergence_text = MathTex(r"\text{Intelligence Gap}", color=YELLOW).scale(0.6).next_to(divergence_arrow, RIGHT)
        self.play(Create(divergence_arrow), FadeIn(divergence_text))
        self.wait(3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 24.86
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
