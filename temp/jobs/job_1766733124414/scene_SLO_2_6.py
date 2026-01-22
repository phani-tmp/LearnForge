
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
                # --- SETUP ---
        # Router (Left)
        router = Circle(radius=0.6, color=WHITE, fill_opacity=0.2).shift(LEFT * 5)
        router_label = Text("Router", font_size=20).next_to(router, UP)
        # Experts (Right) - 3 Experts
        # Expert 0: Top (The popular/overloaded one)
        # Expert 1: Middle
        # Expert 2: Bottom
        experts = VGroup()
        expert_labels = VGroup()
        bias_bars = VGroup() # Visual indicators of the bias term
        for i in range(3):
            # Box
            exp = Square(side_length=1.5, color=BLUE, fill_opacity=0.3)
            exp.shift(RIGHT * 4 + UP * (2.5 - i * 2.5))
            experts.add(exp)
            # Label
            lbl = Text(f"Expert {i+1}", font_size=20).next_to(exp, RIGHT)
            expert_labels.add(lbl)
            # Bias Gauge/Bar (Initially neutral/zero)
            # A vertical line next to the expert showing the bias added to the score
            bar_bg = Rectangle(width=0.2, height=1.5, color=GREY, stroke_width=1).next_to(exp, LEFT, buff=0.2)
            bar_fill = Rectangle(width=0.2, height=0.05, color=YELLOW, fill_opacity=1).move_to(bar_bg.get_center())
            bias_bars.add(VGroup(bar_bg, bar_fill))
        # Connections (Router to Experts)
        connections = VGroup()
        paths = []
        for exp in experts:
            line = Line(router.get_right(), exp.get_left(), color=GREY, stroke_opacity=0.3)
            connections.add(line)
            paths.append(line)
        # Draw Static Layout
        self.play(
            Create(router), Write(router_label),
            Create(experts), Write(expert_labels),
            Create(connections),
            Create(bias_bars),
            run_time=2
        )
        # --- PHASE 1: THE TRAFFIC JAM (Overload) ---
        # Narration Context: "If an expert is overloaded..."
        # Create a batch of packets heading ONLY to Expert 0 (Top)
        bad_packets = VGroup()
        for i in range(15):
            dot = Dot(radius=0.08, color=RED)
            dot.move_to(router.get_center())
            bad_packets.add(dot)
        # Animate congestion
        self.play(
            experts[0].animate.set_color(RED).set_fill(opacity=0.6), # Expert 1 gets angry/red
            experts[1].animate.set_color(GREY), # Others idle
            experts[2].animate.set_color(GREY),
            run_time=1
        )
        # Move packets to Expert 1 and pile up
        animations = []
        for i, dot in enumerate(bad_packets):
            # Staggered movement
            anim = MoveAlongPath(dot, paths[0], rate_func=linear, run_time=2.5)
            animations.append(anim)
        self.play(LaggedStart(*animations, lag_ratio=0.1), run_time=3)
        # Show "Overloaded" text
        overload_text = Text("OVERLOADED", color=RED, font_size=24).next_to(experts[0], UP)
        self.play(FadeIn(overload_text, shift=DOWN), run_time=0.5)
        # --- PHASE 2: THE MATH (Bias Term) ---
        # Narration: "...adds a dynamic bias term to the routing choice."
        # Equation
        equation = MathTex(
            r"\text{Score}", r"=", r"\text{Affinity}", r"+", r"\text{Bias}"
        ).scale(1.2).shift(UP * 3 + LEFT * 1)
        # Background for equation to make it pop
        eq_bg = SurroundingRectangleangle(equation, color=BLACK, fill_opacity=0.8, buff=0.2)
        self.play(
            FadeIn(eq_bg),
            Write(equation),
            run_time=1.5
        )
        # Highlight Bias
        self.play(
            equation[4].animate.set_color(YELLOW),
            Indicate(equation[4], color=YELLOW),
            run_time=1
        )
        # --- PHASE 3: THE ADJUSTMENT (Dial/Gauge) ---
        # Narration: "...lowers its priority score..."
        # Get the fill bar for Expert 0 (Top)
        top_bar_group = bias_bars[0]
        top_bar_fill = top_bar_group[1]
        # Transform the bar to represent negative bias (dropping down)
        new_fill = Rectangle(width=0.2, height=0.7, color=RED, fill_opacity=1).align_to(top_bar_group[0], DOWN).move_to(top_bar_group[0].get_bottom() + UP*0.35)
        # Arrow indicating drop
        down_arrow = Arrow(start=top_bar_group.get_right() + RIGHT*0.5, end=top_bar_group.get_right() + RIGHT*0.5 + DOWN*0.8, color=RED, buff=0)
        self.play(
            Transform(top_bar_fill, new_fill),
            FadeIn(down_arrow),
            experts[0].animate.set_color(ORANGE), # Transitioning
            run_time=2
        )
        # Clean up text
        self.play(
            FadeOut(overload_text),
            FadeOut(down_arrow),
            FadeOut(bad_packets), # Clear old packets
            run_time=1
        )
        # --- PHASE 4: REDISTRIBUTION (Green Flow) ---
        # Narration: "...naturally nudging traffic to other available experts."
        # Create new packets (Green for efficiency)
        good_packets = VGroup()
        packet_paths = []
        # Distribute 20 packets: Few to Exp 0, Many to Exp 1 & 2
        destinations = [0]*4 + [1]*8 + [2]*8 
        random.shuffle(destinations)
        for dest_idx in destinations:
            dot = Dot(radius=0.08, color=GREEN)
            dot.move_to(router.get_center())
            good_packets.add(dot)
            packet_paths.append(paths[dest_idx])
        # Reset Expert Colors to Healthy
        self.play(
            experts[0].animate.set_color(BLUE).set_fill(opacity=0.3),
            experts[1].animate.set_color(BLUE).set_fill(opacity=0.3),
            experts[2].animate.set_color(BLUE).set_fill(opacity=0.3),
            run_time=1
        )
        # Animate balanced flow
        flow_anims = []
        for i, dot in enumerate(good_packets):
            # Move to router then to destination
            anim = MoveAlongPath(dot, packet_paths[i], rate_func=linear, run_time=3)
            flow_anims.append(anim)
        # Add efficiency label
        efficiency_text = Text("Balanced Load", color=GREEN, font_size=36).move_to(UP * 3.5)
        self.play(
            ReplacementTransform(VGroup(eq_bg, equation), efficiency_text),
            LaggedStart(*flow_anims, lag_ratio=0.08),
            run_time=5
        )
        # Final hold to show smooth state
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 21.524
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
