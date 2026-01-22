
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
                # 1. SETUP OBJECTS
        # Expert Nodes
        expert_a = Square(side_length=1.5, color=BLUE, fill_opacity=0.2).move_to(LEFT * 3 + DOWN * 1)
        expert_b = Square(side_length=1.5, color=GREEN, fill_opacity=0.2).move_to(RIGHT * 3 + DOWN * 1)
        label_a = MathTex(r"\text{Expert A}").next_to(expert_a, DOWN)
        label_b = MathTex(r"\text{Expert B}").next_to(expert_b, DOWN)
        # Bias Value Trackers (A starts high/attractive, B starts medium)
        bias_val_a = ValueTracker(0.9)
        bias_val_b = ValueTracker(0.4)
        # Bias Bars Helper Function
        def get_bias_bar(node, tracker, color):
            # Background bar (max capacity)
            bg = Rectangle(width=2, height=0.3, color=GREY, stroke_width=1).next_to(node, UP, buff=0.5)
            # Label
            lbl = MathTex(r"\text{Bias}").scale(0.6).next_to(bg, LEFT)
            # Dynamic foreground bar
            bar = always_redraw(lambda: 
                Rectangle(
                    width=2 * tracker.get_value(), 
                    height=0.3, 
                    color=color, 
                    fill_opacity=0.8, 
                    stroke_width=0
                ).align_to(bg, LEFT)
            )
            # Dynamic Number
            num = always_redraw(lambda: 
                DecimalNumber(
                    tracker.get_value(), 
                    num_decimal_places=2, 
                    color=WHITE
                ).scale(0.6).next_to(bg, RIGHT)
            )
            return VGroup(bg, bar, lbl, num)
        bar_group_a = get_bias_bar(expert_a, bias_val_a, BLUE)
        bar_group_b = get_bias_bar(expert_b, bias_val_b, GREEN)
        # Initial Animation
        self.play(
            FadeIn(expert_a, expert_b),
            Write(label_a), Write(label_b),
            Create(bar_group_a), Create(bar_group_b),
            run_time=2
        )
        # 2. OVERLOADING EXPERT A
        # Narration: "If an expert is overloaded, their Bias score goes down..."
        # Create a pile of packets inside A to represent load
        load_dots_a = VGroup(*[
            Dot(color=YELLOW).scale(0.8).move_to(expert_a.get_center() + np.random.uniform(-0.4, 0.4, 3))
            for _ in range(15)
        ])
        # Incoming stream to A
        incoming_packets_a = VGroup(*[
            Dot(color=YELLOW).move_to(UP * 3 + LEFT * 0.5 * np.random.randn())
            for _ in range(10)
        ])
        # Animate packets going to A
        # Simultaneously, drop Bias A and raise Bias B (since B is idle)
        self.play(
            LaggedStart(
                *[
                    item.animate(run_time=2, rate_func=linear).move_to(expert_a.get_center()) 
                    for item in incoming_packets_a
                ],
                lag_ratio=0.1
            ),
            FadeIn(load_dots_a, run_time=2),
            bias_val_a.animate(run_time=4, rate_func=linear).set_value(0.2), # A gets overloaded
            bias_val_b.animate(run_time=4, rate_func=linear).set_value(0.9), # B is free
            run_time=4
        )
        # Clean up the incoming stream (they are now "inside" the node)
        self.remove(incoming_packets_a)
        # 3. EXPLANATION OVERLAY
        # Narration: "...making them slightly less attractive. If free, Bias goes up."
        equation = MathTex(
            r"\text{Bias}(e) \propto \frac{1}{\text{Load}(e)}"
        ).to_edge(UP)
        self.play(
            Write(equation),
            run_time=1.5
        )
        self.wait(0.5)
        # 4. ROUTING SWITCH TO B
        # Narration: "New packets naturally start flowing to Node B."
        # New stream of packets
        incoming_packets_b = VGroup(*[
            Dot(color=TEAL).move_to(UP * 3 + LEFT * 0.5 * np.random.randn())
            for _ in range(12)
        ])
        # Animate flow to B (since Bias B is now higher)
        self.play(
            LaggedStart(
                *[
                    item.animate(run_time=2, rate_func=smooth).move_to(expert_b.get_center()) 
                    for item in incoming_packets_b
                ],
                lag_ratio=0.1
            ),
            # Slight adjustment as B starts taking load
            bias_val_b.animate(run_time=3, rate_func=linear).set_value(0.7),
            run_time=4
        )
        # 5. CONCLUSION
        # Stabilize visuals
        # Create a pile in B
        load_dots_b = VGroup(*[
            Dot(color=TEAL).scale(0.8).move_to(expert_b.get_center() + np.random.uniform(-0.4, 0.4, 3))
            for _ in range(12)
        ])
        self.remove(incoming_packets_b)
        self.add(load_dots_b)
        final_text = MathTex(r"\text{Balanced Load}").scale(1.2).set_color(YELLOW).move_to(UP * 2)
        self.play(
            FadeOut(equation),
            Transform(VGroup(incoming_packets_b), load_dots_b), # Just to ensure smooth transition logic
            Write(final_text),
            run_time=2
        )
        self.wait(4.188) # Pad to reach ~18.188s total
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.188
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
