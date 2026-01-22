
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
                # Scene 2: The Architecture Explained: DeepSeekMoE and Fine-Grained Expert Specialization - Part 5
        # 1. Setup Experts (The Architecture)
        expert_config = {"height": 2, "width": 1.2, "stroke_width": 4}
        experts = VGroup(*[
            Rectangle(**expert_config, color=BLUE_E).set_fill(BLUE_E, opacity=0.2)
            for _ in range(4)
        ]).arrange(RIGHT, buff=0.8).shift(UP * 1.5)
        expert_labels = VGroup(*[
            Text(f"Expert {i+1}", font_size=20, color=WHITE).next_to(exp, UP, buff=0.1)
            for i, exp in enumerate(experts)
        ])
        # Highlight the problem expert (Expert 1) and idle experts
        target_expert = experts[0]
        idle_experts = VGroup(*experts[1:])
        # Source of data
        data_source = Circle(radius=0.5, color=WHITE).set_fill(GREY, 0.5).to_edge(DOWN).shift(UP*0.5)
        source_label = Text("Input Tokens", font_size=24).next_to(data_source, DOWN)
        self.play(
            FadeIn(experts),
            Write(expert_labels),
            FadeIn(data_source),
            Write(source_label),
            run_time=2
        )
        # 2. Animation: Routing Collapse (Traffic Jam)
        # Create a stream of packets going ONLY to Expert 1
        packets = VGroup()
        num_packets = 25
        path_group = VGroup()
        for i in range(num_packets):
            dot = Dot(color=YELLOW, radius=0.08)
            dot.move_to(data_source.get_center())
            packets.add(dot)
        # Animate packets flowing into Expert 1
        # We stagger the animations to create a stream
        animations = []
        for i, dot in enumerate(packets):
            # Randomize end position slightly within the box to look like a pile-up
            end_pos = target_expert.get_center() + np.array([
                np.random.uniform(-0.4, 0.4),
                np.random.uniform(-0.8, 0.8),
                0
            ])
            # Use linear for flow, but stagger start times via lag_ratio in AnimationGroup later?
            # Actually, manual loop for precise control over the 6 seconds
            pass 
        # We will play this using a lag_ratio in a Successor or AnimationGroup
        # Visualizing the "Overwhelmed" state
        self.play(
            LaggedStart(
                *[
                    MoveAlongPath(
                        dot, 
                        Line(data_source.get_center(), target_expert.get_center() + np.array([np.random.uniform(-0.3,0.3), np.random.uniform(-0.5,0.5), 0])),
                        run_time=2, 
                        rate_func=linear
                    ) 
                    for dot in packets
                ],
                lag_ratio=0.1
            ),
            # While packets move, turn Expert 1 RED and shake it
            target_expert.animate(run_time=4).set_color(RED).set_fill(RED, opacity=0.5),
            idle_experts.animate(run_time=4).set_opacity(0.1), # Idle experts fade
            run_time=5
        )
        # Text: Routing Collapse
        collapse_text = Text("Routing Collapse", font_size=36, color=RED).next_to(experts, DOWN, buff=0.5)
        self.play(Write(collapse_text), run_time=1)
        # 3. The Warning / Auxiliary Loss
        # Clear packets to clean up visual for the math
        self.play(FadeOut(packets), FadeOut(source_label), FadeOut(data_source), run_time=1)
        # Siren Icon
        siren_body = Circle(radius=0.4, color=RED, fill_opacity=1).move_to(UP * 2 + RIGHT * 5)
        siren_light = Circle(radius=0.6, color=RED, stroke_width=0).set_opacity(0.5).move_to(siren_body)
        warning_text = Text("!", font_size=40, color=WHITE).move_to(siren_body)
        siren_group = VGroup(siren_body, siren_light, warning_text).next_to(collapse_text, RIGHT, buff=1)
        self.play(FadeIn(siren_group), run_time=1)
        # Flash effect
        self.play(
            siren_light.animate.scale(1.5).set_opacity(0),
            rate_func=linear,
            run_time=1
        )
        # 4. The Equation (Auxiliary Loss)
        # Move collapse text away
        self.play(
            FadeOut(collapse_text),
            FadeOut(siren_group),
            experts.animate.scale(0.7).to_edge(UP),
            expert_labels.animate.scale(0.7).to_edge(UP).shift(UP*0.3),
            run_time=1.5
        )
        # Math: Total Loss = Task Loss + Penalty
        loss_eq = MathTex(
            r"\mathcal{L}_{total}", r"=", r"\mathcal{L}_{task}", r"+", r"\alpha \cdot \mathcal{L}_{aux}"
        ).scale(1.5).move_to(ORIGIN)
        loss_eq[4].set_color(RED) # Highlight the penalty term
        self.play(Write(loss_eq), run_time=2)
        # Label for the equation parts
        penalty_label = Text("Balance Penalty", font_size=24, color=RED).next_to(loss_eq[4], DOWN, buff=0.5)
        arrow = Arrow(penalty_label.get_top(), loss_eq[4].get_bottom(), color=RED, buff=0.1)
        self.play(FadeIn(penalty_label), Create(arrow), run_time=1.5)
        # 5. The Consequence: Slowing Down
        # Move equation up
        self.play(
            VGroup(loss_eq, penalty_label, arrow).animate.shift(UP * 1.5).scale(0.8),
            run_time=1.5
        )
        # Visualizing "Learning Speed"
        speed_bar_bg = Rectangle(width=6, height=0.5, color=GREY)
        speed_bar_fill = Rectangle(width=0.1, height=0.5, color=GREEN, fill_opacity=1).align_to(speed_bar_bg, LEFT)
        speed_label = Text("Learning Progress", font_size=24).next_to(speed_bar_bg, UP)
        bar_group = VGroup(speed_bar_bg, speed_bar_fill, speed_label).shift(DOWN * 1.5)
        self.play(Create(bar_group), run_time=1)
        # Animate the bar filling fast, then hitting the "penalty" and crawling
        # Fast part
        self.play(
            speed_bar_fill.animate(rate_func=linear).stretch_to_fit_width(2),
            run_time=1
        )
        # Hit penalty -> Color change and slow down
        distraction_text = Text("Model Distracted", font_size=24, color=ORANGE).next_to(speed_bar_bg, DOWN)
        self.play(
            speed_bar_fill.animate.set_color(ORANGE),
            FadeIn(distraction_text),
            run_time=0.5
        )
        # Slow part
        self.play(
            speed_bar_fill.animate(rate_func=linear).stretch_to_fit_width(2.5), # Only grows a tiny bit more
            run_time=3.5 # Takes a long time
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 21.668
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
