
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

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Scene 1: The AI Architect: From Quant Analyst to Founder - Part 2
        # Duration: Approx 15.86 seconds
        # VISUAL SETUP:
        # 1. Split Screen: UMD (Left), Kinetic Potential (Right).
        # 2. Right side animates: Website -> Chatbot -> Graph Metrics.
        # 3. Keywords appear over the visualizations.
        # Create divider
        divider = Line(UP * 3.5, DOWN * 3.5, color=GREY)
        # --- LEFT SIDE: UMD ---
        umd_circle = Circle(radius=1.2, color=RED, fill_opacity=0.1)
        umd_text = Text("UMD", font_size=60, weight="BOLD", color=RED)
        umd_sub = Text("Masters: Applied ML", font_size=24, color=WHITE).next_to(umd_circle, DOWN)
        umd_group = VGroup(umd_circle, umd_text, umd_sub).move_to(LEFT * 3.5)
        # --- RIGHT SIDE: KINETIC POTENTIAL ---
        kp_title = Text("Kinetic Potential", font_size=32, color=BLUE).move_to(RIGHT * 3.5 + UP * 3)
        # Website Mockup
        browser_frame = RoundedRectangle(height=3, width=4.5, corner_radius=0.1, color=WHITE, stroke_width=2)
        header_bar = Rectangle(height=0.5, width=4.5, color=BLUE_E, fill_opacity=1).align_to(browser_frame, UP)
        header_dots = VGroup(*[Circle(radius=0.05, color=WHITE, fill_opacity=1) for _ in range(3)]).arrange(RIGHT, buff=0.1)
        header_dots.align_to(header_bar, LEFT).shift(RIGHT * 0.2)
        content_lines = VGroup(*[Line(LEFT, RIGHT, color=GREY_B, stroke_width=2).set_width(3) for _ in range(3)]).arrange(DOWN, buff=0.3)
        content_lines.move_to(browser_frame)
        website_group = VGroup(browser_frame, header_bar, header_dots, content_lines).move_to(RIGHT * 3.5)
        # Chatbot Icon
        bot_bubble = RoundedRectangle(height=0.8, width=1.2, corner_radius=0.3, color=GREEN, fill_opacity=0.8)
        bot_text = Text("Hi!", font_size=24, color=WHITE).move_to(bot_bubble)
        bot_tail = Triangle(color=GREEN, fill_opacity=0.8).scale(0.15).rotate(PI).next_to(bot_bubble, DL, buff=-0.1)
        chatbot_icon = VGroup(bot_bubble, bot_text, bot_tail).move_to(website_group.get_corner(DR) + UL * 0.8 + LEFT * 0.2)
        # --- GRAPH ELEMENTS ---
        # Axes
        axes = Axes(
            x_range=[0, 3, 1],
            y_range=[0, 10, 2],
            x_length=3,
            y_length=2.5,
            axis_config={"include_tip": False, "color": GREY},
        ).move_to(RIGHT * 3.5 + DOWN * 0.5)
        # Initial Bars
        bar_cost = Rectangle(width=0.6, height=2.0, color=RED, fill_opacity=0.7)
        bar_eff = Rectangle(width=0.6, height=0.5, color=GREEN, fill_opacity=0.7)
        # Position bars on axes (1 and 2 on x-axis)
        bar_cost.move_to(axes.c2p(0.8, 0), aligned_edge=DOWN)
        bar_eff.move_to(axes.c2p(2.2, 0), aligned_edge=DOWN)
        initial_bars = VGroup(bar_cost, bar_eff)
        # Target Bars (Cost shrinks, Efficiency grows)
        bar_cost_target = Rectangle(width=0.6, height=1.7, color=RED, fill_opacity=0.7) # 15% drop (visual approx)
        bar_eff_target = Rectangle(width=0.6, height=2.2, color=GREEN, fill_opacity=0.7) # Significant rise
        bar_cost_target.move_to(axes.c2p(0.8, 0), aligned_edge=DOWN)
        bar_eff_target.move_to(axes.c2p(2.2, 0), aligned_edge=DOWN)
        # Labels
        label_cost = Text("Cost", font_size=20, color=RED).next_to(bar_cost, DOWN)
        label_eff = Text("Efficiency", font_size=20, color=GREEN).next_to(bar_eff, DOWN)
        pct_text = Text("-15%", font_size=24, color=RED).next_to(bar_cost_target, UP)
        graph_group = VGroup(axes, initial_bars, label_cost, label_eff)
        # Keywords
        kw_fullstack = Text("Full Stack AI", font_size=36, color=YELLOW).move_to(RIGHT * 3.5 + UP * 0.5)
        kw_pageaware = Text("Page-Aware Chatbot", font_size=36, color=TEAL).move_to(RIGHT * 3.5 + UP * 1.5)
        # --- ANIMATION SEQUENCE ---
        # 1. Setup Split Screen (0s - 2s)
        self.play(
            Create(divider),
            FadeIn(umd_group, shift=RIGHT),
            Write(kp_title),
            run_time=2
        )
        # 2. Website & Chatbot (2s - 6s)
        # "While pursuing his Masters... he engineered full-stack AI systems..."
        self.play(Create(website_group), run_time=1.5)
        self.wait(0.5)
        # Chatbot pops in
        # "He built page-aware chatbots..."
        self.play(
            FadeIn(chatbot_icon, scale=0.5),
            FadeIn(kw_pageaware, shift=UP),
            run_time=1.5
        )
        self.wait(0.5)
        # 3. Transition to Graph (6s - 11s)
        # "that cut telephony costs by fifteen percent."
        # Fade out website elements, fade in graph axes
        self.play(
            FadeOut(website_group),
            FadeOut(chatbot_icon),
            FadeOut(kw_pageaware),
            FadeIn(graph_group),
            run_time=1.5
        )
        # Animate Bars
        self.play(
            Transform(bar_cost, bar_cost_target),
            Transform(bar_eff, bar_eff_target),
            run_time=2
        )
        # Flash the percentage savings
        self.play(
            Write(pct_text),
            Flash(pct_text, color=RED, line_length=0.2),
            run_time=1.5
        )
        # 4. Final Keyword (11s - 15.86s)
        # "Full Stack AI"
        self.play(
            FadeOut(graph_group),
            FadeOut(pct_text),
            FadeIn(kw_fullstack, scale=1.2),
            run_time=2
        )
        self.wait(2.86) # Pad to reach ~15.86s
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.86
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
