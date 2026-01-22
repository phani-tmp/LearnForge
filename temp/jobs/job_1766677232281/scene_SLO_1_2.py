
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
        # --- PART 1: MULTI-TOKEN PREDICTION (0s - 8s) ---
        # Narration: "And it’s incredibly efficient. They used 'Multi-Token Prediction,' 
        # teaching the model to guess several future words at once to plan better."
        # 1. Setup Model representation
        model_rect = Rectangle(width=3, height=1.5, color=BLUE, fill_opacity=0.2)
        model_label = Text("DeepSeek-V3", font_size=24, color=BLUE).move_to(model_rect.get_center())
        model_group = VGroup(model_rect, model_label).to_edge(LEFT, buff=1)
        # 2. Setup Sentence flow
        # Context: "The quick brown fox"
        context_text = Text("The quick brown fox", font_size=36).next_to(model_group, RIGHT, buff=0.5)
        # Standard prediction (Next word)
        next_word = Text("jumps", font_size=36, color=YELLOW).next_to(context_text, RIGHT, buff=0.2)
        # Ghost tokens (Multi-token prediction)
        ghost_1 = Text("over", font_size=36, color=TEAL, fill_opacity=0.5).next_to(next_word, RIGHT, buff=0.2)
        ghost_2 = Text("the", font_size=36, color=TEAL, fill_opacity=0.5).next_to(ghost_1, RIGHT, buff=0.2)
        ghost_3 = Text("lazy", font_size=36, color=TEAL, fill_opacity=0.5).next_to(ghost_2, RIGHT, buff=0.2)
        mtp_label = Text("Multi-Token Prediction", font_size=24, color=TEAL).next_to(VGroup(next_word, ghost_3), UP)
        # Animations
        self.play(Create(model_group), Write(context_text), run_time=1.5)
        self.wait(0.5)
        # Show standard word then ghost words popping up simultaneously
        self.play(
            FadeIn(next_word, shift=UP),
            run_time=0.5
        )
        self.play(
            FadeIn(ghost_1, shift=UP),
            FadeIn(ghost_2, shift=UP),
            FadeIn(ghost_3, shift=UP),
            Write(mtp_label),
            run_time=1.5
        )
        # Solidify ghost tokens to show they become real
        self.play(
            ghost_1.animate.set_opacity(1),
            ghost_2.animate.set_opacity(1),
            ghost_3.animate.set_opacity(1),
            run_time=1.0
        )
        self.wait(2) # Finish Part 1 explanation
        # --- PART 2: COST COMPARISON (8s - 16s) ---
        # Narration: "Combined with smart training tricks, DeepSeek-V3 matches top-tier models like GPT-4o, 
        # but it only cost about 5.6 million dollars to train."
        # Clear previous scene
        self.play(
            FadeOut(model_group), 
            FadeOut(context_text), 
            FadeOut(next_word), 
            FadeOut(ghost_1), 
            FadeOut(ghost_2), 
            FadeOut(ghost_3), 
            FadeOut(mtp_label),
            run_time=0.5
        )
        # Split Screen Setup
        separator = Line(UP*3, DOWN*3, color=GREY)
        # Left Side: Competitor
        comp_header = Text("Others / GPT-4o", font_size=32, color=GREY).move_to(UL + DOWN + RIGHT*2)
        comp_box = Square(side_length=2, color=GREY, fill_opacity=0.1).next_to(comp_header, DOWN)
        comp_price = Text("$100M+", font_size=48, color=RED).move_to(comp_box.get_center())
        # Right Side: DeepSeek
        ds_header = Text("DeepSeek-V3", font_size=32, color=BLUE).move_to(UR + DOWN + LEFT*2)
        ds_box = Square(side_length=2, color=BLUE, fill_opacity=0.1).next_to(ds_header, DOWN)
        # Price tag starts high and large for impact
        ds_price = Text("$5.6M", font_size=60, color=GREEN, weight="BOLD")
        ds_price.move_to(ds_box.get_center() + UP*2).scale(1.5)
        ds_price_final = Text("$5.6M", font_size=48, color=GREEN).move_to(ds_box.get_center())
        # Animate Structure
        self.play(Create(separator), Write(comp_header), Create(comp_box), run_time=1)
        self.play(Write(comp_price), run_time=1)
        self.play(Write(ds_header), Create(ds_box), run_time=1)
        # Smash Effect for Price
        self.play(
            Transform(ds_price, ds_price_final),
            run_time=0.5,
            rate_func=rush_into
        )
        # Shake camera/scene slightly for impact (simulated by wiggling the price)
        self.play(Wiggle(ds_price), run_time=0.5)
        self.wait(3)
        # --- PART 3: EFFICIENCY GRAPH (16s - 21.5s) ---
        # Narration: "That is pennies in the world of big AI!"
        # Transition to Graph
        graph_group = VGroup(separator, comp_header, comp_box, comp_price, ds_header, ds_box, ds_price)
        # Graph Elements
        axes = VGroup(
            Line(DOWN, UP*2, color=WHITE), # Y axis
            Line(LEFT, RIGHT, color=WHITE).rotate(90*DEGREES) # Just a vertical line visual
        ).move_to(ORIGIN)
        perf_arrow = Arrow(start=ORIGIN, end=UP*2.5 + RIGHT*2, color=GREEN, buff=0)
        perf_label = Text("Performance", font_size=28, color=GREEN).next_to(perf_arrow.get_end(), UP)
        cost_arrow = Arrow(start=ORIGIN, end=DOWN*2.5 + RIGHT*2, color=YELLOW, buff=0)
        cost_label = Text("Cost", font_size=28, color=YELLOW).next_to(cost_arrow.get_end(), DOWN)
        center_text = Text("DeepSeek-V3", font_size=24, color=BLUE).move_to(ORIGIN).shift(LEFT*1.5)
        self.play(
            ReplacementTransform(graph_group, center_text),
            run_time=1
        )
        self.play(
            GrowArrow(perf_arrow),
            Write(perf_label),
            GrowArrow(cost_arrow),
            Write(cost_label),
            run_time=1.5
        )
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
