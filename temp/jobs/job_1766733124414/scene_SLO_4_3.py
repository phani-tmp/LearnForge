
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
                # --- SCENE SETUP ---
        # 1. Define Experts
        # Smart Expert (Top Right)
        expert_smart = Square(side_length=1.5, color=BLUE, fill_opacity=0.2).move_to(RIGHT * 3 + UP * 1.5)
        label_smart = Text("Capable", font_size=20, color=BLUE).next_to(expert_smart, UP)
        icon_smart = MathTex(r"\checkmark", color=BLUE).scale(1.5).move_to(expert_smart)
        # Confused Expert (Bottom Right)
        expert_weak = Square(side_length=1.5, color=RED, fill_opacity=0.2).move_to(RIGHT * 3 + DOWN * 1.5)
        label_weak = Text("Less Capable", font_size=20, color=RED).next_to(expert_weak, DOWN)
        icon_weak = MathTex(r"?", color=RED).scale(1.5).move_to(expert_weak)
        experts_group = VGroup(expert_smart, label_smart, icon_smart, expert_weak, label_weak, icon_weak)
        # Router (Left)
        router_node = Circle(radius=0.6, color=WHITE, fill_opacity=0.1).move_to(LEFT * 4)
        router_label = Text("Router", font_size=24).next_to(router_node, UP)
        # Initial Lines
        path_to_smart = Line(router_node.get_right(), expert_smart.get_left(), color=GREY_B)
        path_to_weak = Line(router_node.get_right(), expert_weak.get_left(), color=GREY_B)
        # --- ANIMATION PART 1: The Problem (Imbalance) ---
        # Show layout
        self.play(
            Create(router_node), Write(router_label),
            Create(experts_group),
            Create(path_to_smart), Create(path_to_weak),
            run_time=2
        )
        # Show natural flow (Packets going to the smart expert)
        # Narration: "The traditional solution is to force the system to spread the work."
        packets_smart = VGroup(*[Dot(color=YELLOW) for _ in range(3)])
        for packet in packets_smart:
            packet.move_to(router_node.get_right())
            self.play(
                MoveAlongPath(packet, path_to_smart),
                run_time=0.8,
                rate_func=linear
            )
            self.play(FadeOut(packet), run_time=0.1)
        # --- ANIMATION PART 2: The Referee (Auxiliary Loss) ---
        # Narration: "It uses an 'Auxiliary Loss,' which is basically a penalty for imbalance."
        # Visualizing the Referee/Whistle
        # A geometric representation of a whistle and a barrier
        whistle_body = Rectangle(width=0.6, height=0.4, color=GOLD, fill_opacity=1)
        whistle_neck = Line(whistle_body.get_right(), whistle_body.get_right() + RIGHT*0.4, color=GOLD, stroke_width=5)
        whistle_ball = Circle(radius=0.25, color=GOLD, fill_opacity=1).next_to(whistle_neck, RIGHT, buff=0)
        whistle_icon = VGroup(whistle_body, whistle_neck, whistle_ball).rotate(PI/6).move_to(UP * 0.5 + LEFT * 0.5)
        aux_label = MathTex(r"\mathcal{L}_{aux}", color=GOLD).next_to(whistle_icon, UP)
        # The Barrier (Force Field)
        barrier = Line(UP, DOWN, color=RED).scale(0.8).move_to(path_to_smart.point_from_proportion(0.3))
        barrier_glow = barrier.copy().set_stroke(width=10, opacity=0.3)
        self.play(
            FadeIn(whistle_icon),
            Write(aux_label),
            run_time=1
        )
        # Whistle Blow
        tweet = Text("TWEET!", font_size=36, color=YELLOW, weight=BOLD).next_to(whistle_icon, UR)
        self.play(
            Wiggle(whistle_icon),
            Write(tweet),
            Create(barrier),
            Create(barrier_glow),
            run_time=1.5
        )
        self.play(FadeOut(tweet), run_time=0.5)
        # --- ANIMATION PART 3: Diverted Flow ---
        # Narration: "It forces the model to send work to less capable experts just to keep the lines even."
        # Create a diverted path: Starts towards smart, hits barrier, goes to weak
        diverted_path = CubicBezier(
            router_node.get_right(),
            barrier.get_center() + LEFT*0.2, # Control point 1 (hitting barrier)
            barrier.get_center() + DOWN*1.0, # Control point 2 (deflecting)
            expert_weak.get_left()
        )
        packets_diverted = VGroup(*[Dot(color=YELLOW) for _ in range(4)])
        # Animate packets hitting the barrier and going down
        for i, packet in enumerate(packets_diverted):
            packet.move_to(router_node.get_right())
            # Fast move to barrier
            self.play(
                MoveAlongPath(packet, diverted_path),
                run_time=1.2,
                rate_func=smooth
            )
            # Flash the weak expert to show "Confusion" / Bad output
            if i == 0:
                self.play(Indicate(icon_weak, color=RED_E, scale_factor=1.2), run_time=0.5)
            self.play(FadeOut(packet), run_time=0.1)
        # --- ANIMATION PART 4: The Trade-off Graph ---
        # Narration: "It balances the load, but it hurts the quality of the answers."
        # Shift everything left to make room for graph
        scene_objects = VGroup(
            router_node, router_label, experts_group, 
            path_to_smart, path_to_weak, 
            whistle_icon, aux_label, barrier, barrier_glow
        )
        self.play(
            scene_objects.animate.scale(0.7).to_edge(LEFT),
            run_time=1.5
        )
        # Draw Graph axes
        axes = Axes(
            x_range=[0, 5],
            y_range=[0, 10],
            axis_config={"include_tip": False},
            x_length=4,
            y_length=3
        ).to_edge(RIGHT).shift(LEFT * 0.5)
        x_label = Text("Training Steps", font_size=16).next_to(axes.x_axis, DOWN)
        # Curves
        # Load Balance (Goes UP - Good technically)
        graph_balance = axes.plot(lambda x: 2 + 1.2*x, color=GREEN)
        label_balance = Text("Load Balance", font_size=16, color=GREEN).next_to(graph_balance.get_end(), UR, buff=0.1)
        # Accuracy (Goes DOWN/Stagnates - Bad for quality)
        graph_accuracy = axes.plot(lambda x: 8 - 0.8*x, color=RED)
        label_accuracy = Text("Accuracy", font_size=16, color=RED).next_to(graph_accuracy.get_end(), DR, buff=0.1)
        self.play(
            Create(axes),
            Write(x_label),
            run_time=1
        )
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
        # Final pause for emphasis
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.764
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
