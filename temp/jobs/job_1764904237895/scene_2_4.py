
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
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Scene: The Burden of Sepsis and SSIs - Part 4
        # Duration: ~13.5 seconds
        # 1. SETUP VISUALS
        # -----------------------------------------
        # --- Calendar (Hospital Stay) ---
        # Create a grid representing 4 weeks
        calendar_days = VGroup()
        for r in range(4):
            for c in range(7):
                day = Square(side_length=0.3)
                day.set_stroke(color=GREY, width=2)
                day.set_fill(color=BLACK, opacity=0.0)
                calendar_days.add(day)
        calendar_days.arrange_in_grid(rows=4, cols=7, buff=0.05)
        calendar_header = Text("Hospital Stay", font_size=24, color=WHITE).next_to(calendar_days, UP, buff=0.2)
        calendar_group = VGroup(calendar_header, calendar_days).to_edge(LEFT, buff=1.5)
        # --- Graph (Costs) ---
        axes = VGroup(
            Line(start=ORIGIN, end=UP*3, color=WHITE), # Y axis
            Line(start=ORIGIN, end=RIGHT*4, color=WHITE) # X axis
        )
        axes.to_edge(RIGHT, buff=1.5).shift(DOWN*0.5)
        # Bars
        bar_normal = Rectangle(width=0.8, height=1.0, color=BLUE, fill_opacity=0.8)
        bar_normal.move_to(axes[1].get_start() + RIGHT*1 + UP*0.5) # Position on X axis
        bar_sepsis = Rectangle(width=0.8, height=0.1, color=RED, fill_opacity=0.8) # Starts small
        bar_sepsis.move_to(axes[1].get_start() + RIGHT*3 + UP*0.05) 
        # Labels
        label_y = Text("Cost", font_size=20).next_to(axes[0], UP)
        label_normal = Text("Normal", font_size=16).next_to(bar_normal, DOWN)
        label_sepsis = Text("Sepsis/SSI", font_size=16).next_to(bar_sepsis, DOWN).shift(DOWN*0.5) # Shift down to avoid overlap initially
        graph_group = VGroup(axes, bar_normal, bar_sepsis, label_y, label_normal, label_sepsis)
        # --- Weight (Burden/Mortality) ---
        # A block representing the system
        system_block = Rectangle(width=4, height=2, color=BLUE, fill_opacity=0.5)
        system_label = Text("Healthcare System", font_size=24).move_to(system_block)
        system_group = VGroup(system_block, system_label).move_to(ORIGIN).shift(DOWN*1)
        # A heavy weight
        weight_block = Rectangle(width=3, height=1.5, color=GREY, fill_opacity=1)
        weight_label = Text("Sepsis Burden", font_size=24, color=BLACK).move_to(weight_block)
        weight_group = VGroup(weight_block, weight_label).next_to(system_group, UP, buff=3) # Start high up
        # Mortality Text
        mortality_text = Text("Mortality Rate ↑", font_size=36, color=RED).next_to(weight_group, UP)
        # 2. ANIMATION SEQUENCE
        # -----------------------------------------
        # --- Segment 1: Prolonged Stays (Calendar) ---
        # Narration: "The burden of sepsis and SSIs is measurable and heavy. These complications directly lead to prolonged hospital stays,"
        self.play(FadeIn(calendar_group))
        # Animate filling the days
        # Week 1 (Normal)
        week1 = calendar_days[0:7]
        self.play(
            week1.animate.set_fill(GREEN, 0.8),
            run_time=1
        )
        # Weeks 2-4 (Extended/Sepsis)
        weeks_extra = calendar_days[7:]
        self.play(
            weeks_extra.animate.set_fill(RED, 0.8),
            run_time=2
        )
        self.wait(0.5)
        # --- Segment 2: Increased Costs (Graph) ---
        # Narration: "increased healthcare costs,"
        self.play(Create(axes), Write(label_y))
        self.play(FadeIn(bar_normal), Write(label_normal))
        # Animate Sepsis bar growing rapidly
        bar_sepsis_target = Rectangle(width=0.8, height=2.8, color=RED, fill_opacity=0.8)
        bar_sepsis_target.move_to(axes[1].get_start() + RIGHT*3 + UP*1.4) # Re-position center based on new height
        self.play(
            FadeIn(bar_sepsis),
            Write(label_sepsis),
            Transform(bar_sepsis, bar_sepsis_target),
            run_time=2
        )
        # --- Segment 3: The Weight (Mortality) ---
        # Narration: "and unfortunately, higher rates of patient mortality."
        # Clear previous visuals to focus on the burden
        self.play(
            FadeOut(calendar_group),
            FadeOut(graph_group),
            FadeIn(system_group),
            FadeIn(weight_group),
            run_time=1.5
        )
        # Animate the weight crashing down and squishing the system
        squished_block = Rectangle(width=5, height=1, color=RED, fill_opacity=0.5) # Wider and shorter
        squished_block.move_to(ORIGIN + DOWN*1.5)
        squished_label = Text("Healthcare System", font_size=20).move_to(squished_block)
        squished_group = VGroup(squished_block, squished_label)
        # Target position for weight (resting on squished block)
        weight_target = weight_group.copy().next_to(squished_block, UP, buff=0)
        self.play(
            Transform(system_group, squished_group),
            Transform(weight_group, weight_target),
            run_time=1.0,
            rate_func=rush_into
        )
        # Shake effect (simulated by small wiggles) or just flash red
        self.play(
            system_group.animate.set_color(RED),
            FadeIn(mortality_text),
            run_time=0.5
        )
        self.wait(4) # Hold for narration to finish
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.556
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
