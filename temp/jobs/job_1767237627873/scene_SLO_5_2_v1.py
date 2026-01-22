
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
                # Scene 5: Understanding Bases: Soapy Substances and Hydroxides - Part 2
        # Duration: ~18.5 seconds
        # 1. Setup Stage: Beaker and Soapy Water (Left Side)
        beaker_outline = VGroup(
            Line(start=LEFT*1.5 + UP*0.5, end=LEFT*1.5 + DOWN*2.5), # Left wall
            Line(start=LEFT*1.5 + DOWN*2.5, end=RIGHT*1.5 + DOWN*2.5), # Bottom
            Line(start=RIGHT*1.5 + DOWN*2.5, end=RIGHT*1.5 + UP*0.5) # Right wall
        ).set_stroke(WHITE, 4).shift(LEFT * 3)
        water_level = Rectangle(width=3, height=2.5)
        water_level.set_stroke(width=0)
        water_level.set_fill(TEAL, opacity=0.5)
        water_level.align_to(beaker_outline.get_bottom(), DOWN)
        water_level.align_to(beaker_outline.get_center(), RIGHT) # Center horizontally in beaker
        # Bubbles to indicate soapy water
        bubbles = VGroup()
        for _ in range(8):
            b = Circle(radius=0.1, color=WHITE, stroke_width=1).set_fill(WHITE, opacity=0.3)
            bubbles.add(b)
        bubbles.arrange_in_grid(rows=2, cols=4, buff=0.2)
        bubbles.move_to(water_level.get_center() + DOWN*0.5)
        beaker_group = VGroup(beaker_outline, water_level, bubbles)
        label_soap = MathTex(r"\text{Soapy Water (Base)}").scale(0.6).next_to(beaker_group, DOWN)
        # 2. Setup Stage: Litmus Paper (Initially Red)
        # We split the paper into top and bottom parts to animate the color change of the submerged part easily
        paper_width = 0.6
        paper_height = 3.0
        litmus_top = Rectangle(width=paper_width, height=paper_height/2)
        litmus_bottom = Rectangle(width=paper_width, height=paper_height/2)
        litmus_top.set_fill(RED, opacity=1).set_stroke(RED_E, 1)
        litmus_bottom.set_fill(RED, opacity=1).set_stroke(RED_E, 1)
        # Align them to form one strip
        litmus_bottom.next_to(litmus_top, DOWN, buff=0)
        litmus_strip = VGroup(litmus_top, litmus_bottom)
        litmus_strip.move_to(beaker_group.get_top() + UP * 2) # Start above beaker
        label_litmus = MathTex(r"\text{Red Litmus}").scale(0.6).next_to(litmus_strip, UP)
        # 3. Text/Right Side Elements
        rule_text_1 = MathTex(r"\text{Base Property:}").scale(0.8).move_to(RIGHT * 3 + UP * 1)
        rule_text_2 = MathTex(r"\text{Red Litmus} \rightarrow \text{Blue}").scale(0.9).next_to(rule_text_1, DOWN, buff=0.5)
        # Color the text parts
        rule_text_2[0][0:9].set_color(RED) # "Red Litmus"
        rule_text_2[0][10:14].set_color(BLUE) # "Blue"
        # ANIMATION SEQUENCE ---------------------------------------------------------
        # 0-3s: Introduce Beaker and Paper
        self.play(
            Create(beaker_outline),
            FadeIn(water_level),
            FadeIn(bubbles),
            Write(label_soap),
            run_time=2,
            rate_func=smooth
        )
        self.play(
            FadeIn(litmus_strip),
            Write(label_litmus),
            run_time=1,
            rate_func=linear
        )
        # 3-8s: Dipping Action
        # Move paper down into the water
        dip_target = beaker_group.get_center() + UP * 0.5
        self.play(
            litmus_strip.animate.move_to(dip_target),
            label_litmus.animate.next_to(dip_target, UP, buff=1.8), # Keep label following, but slightly higher offset
            run_time=3,
            rate_func=smooth
        )
        self.wait(1)
        # 8-13s: Reaction (Color Change)
        # Transform the bottom half to Blue
        self.play(
            litmus_bottom.animate.set_fill(BLUE).set_stroke(BLUE_E),
            run_time=2,
            rate_func=smooth
        )
        # Indication arrow
        arrow = Arrow(start=LEFT*0.5, end=litmus_bottom.get_right(), color=YELLOW)
        self.play(GrowArrow(arrow), run_time=1)
        self.wait(1)
        # 13-18.5s: Conclusion Text
        self.play(
            Write(rule_text_1),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            Write(rule_text_2),
            run_time=2,
            rate_func=smooth
        )
        # Final highlight box around the rule
        box = SurroundingRectangle(rule_text_2, color=YELLOW, buff=0.2)
        self.play(Create(box), run_time=1)
        self.wait(1)
        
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
