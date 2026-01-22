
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
        # SCENE 8: Introduction to Salts - Part 4 (Acidic Salts)
        # ---------------------------------------------------------
        # 1. Setup Objects: Beaker and Liquid
        # Create a U-shaped beaker using lines and arcs
        beaker_width = 3.5
        beaker_height = 4
        # Beaker outline (Glass)
        beaker_left = Line(UL, DL).set_length(beaker_height)
        beaker_bottom = Line(DL, DR).set_length(beaker_width)
        beaker_right = Line(DR, UR).set_length(beaker_height)
        beaker_outline = VGroup(beaker_left, beaker_bottom, beaker_right)
        beaker_outline.arrange(RIGHT, buff=0, aligned_edge=DOWN)
        beaker_outline.set_stroke(WHITE, 4)
        beaker_outline.move_to(DOWN * 0.5)
        # Liquid inside (Acidic Salt Solution)
        liquid = Rectangle(
            width=beaker_width - 0.2, 
            height=beaker_height * 0.6
        )
        liquid.set_stroke(width=0)
        liquid.set_fill(TEAL, opacity=0.5) # Acidic solution visual
        liquid.move_to(beaker_outline.get_bottom() + UP * (liquid.get_height()/2 + 0.1))
        # Label for the jar
        jar_label = MathTex(r"\text{Acidic Salt Solution}")
        jar_label.scale(0.8)
        jar_label.next_to(beaker_outline, DOWN, buff=0.5)
        # Group container elements
        container_group = VGroup(beaker_outline, liquid, jar_label)
        # 2. Setup Objects: Litmus Paper
        # We create the strip in two parts (top and bottom) to animate the color change easily
        strip_width = 0.6
        strip_height = 3.5
        strip_top = Rectangle(width=strip_width, height=strip_height/2)
        strip_top.set_fill(BLUE, opacity=1).set_stroke(WHITE, 1)
        strip_bottom = Rectangle(width=strip_width, height=strip_height/2)
        strip_bottom.set_fill(BLUE, opacity=1).set_stroke(WHITE, 1) # Initially Blue
        litmus_strip = VGroup(strip_top, strip_bottom)
        litmus_strip.arrange(DOWN, buff=0)
        # Position strip above the beaker initially
        litmus_strip.move_to(beaker_outline.get_top() + UP * 2.5)
        # 3. Animation Sequence
        # Phase 1: Intro (0s - 3s)
        # Fade in the beaker and label
        self.play(
            FadeIn(container_group, shift=UP),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1)
        # Phase 2: Introduce Litmus Paper (3s - 5s)
        # Show the strip moving into view
        self.play(
            FadeIn(litmus_strip, shift=DOWN),
            run_time=2,
            rate_func=smooth
        )
        # Phase 3: Dipping Action (5s - 8s)
        # Move the strip down into the liquid
        # Calculate target position: bottom of strip sits near bottom of beaker
        target_y = liquid.get_center()[1]
        self.play(
            litmus_strip.animate.move_to([litmus_strip.get_center()[0], target_y + 0.5, 0]),
            run_time=3,
            rate_func=linear
        )
        # Phase 4: Chemical Reaction (8s - 11s)
        # Change the bottom half of the strip to RED
        # We use the 'strip_bottom' reference we created earlier
        self.play(
            strip_bottom.animate.set_fill(RED),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1)
        # Phase 5: Text Overlay / Conclusion (11s - 13.77s)
        # Display the rule
        reaction_text = MathTex(r"\text{Blue Litmus} \rightarrow \text{Red}")
        reaction_text.scale(1.2)
        reaction_text.set_color_by_tex("Blue", BLUE)
        reaction_text.set_color_by_tex("Red", RED)
        reaction_text.move_to(UP * 2.5) # Place in empty space above
        indicator_arrow = Arrow(start=strip_bottom.get_right(), end=strip_bottom.get_right() + RIGHT * 1.5, color=WHITE)
        acidic_text = MathTex(r"\text{Acidic!}").next_to(indicator_arrow, RIGHT).set_color(RED)
        self.play(
            Write(reaction_text),
            GrowArrow(indicator_arrow),
            FadeIn(acidic_text),
            run_time=2.5,
            rate_func=smooth
        )
        # Final pause to fill exactly ~13.77s
        self.wait(0.27)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 5
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
