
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
                # Function to create test tube geometry
        def create_test_tube(liquid_color, label_text):
            # Dimensions
            tube_w, tube_h = 1.2, 3.5
            liq_h = 2.0
            # Glass Outline (U-shape)
            # Left line, Arc DOWN, Right line
            glass = VGroup(
                Line(UL * tube_w/2 + UP * tube_h/2, DL * tube_w/2 + DOWN * (tube_h/2 - tube_w/2)),
                Arc(radius=tube_w/2, start_angle=PI, angle=-PI, arc_center=DOWN * (tube_h/2 - tube_w/2)),
                Line(DR * tube_w/2 + DOWN * (tube_h/2 - tube_w/2), UR * tube_w/2 + UP * tube_h/2)
            ).set_stroke(WHITE, 4)
            # Liquid (Rectangle + Circle)
            # Circle for the DOWN
            liq_base = Circle(radius=tube_w/2).set_stroke(width=0).set_fill(liquid_color, 0.7)
            liq_base.move_to(DOWN * (tube_h/2 - tube_w/2))
            # Rectangle for the body
            liq_body = Rectangle(width=tube_w, height=liq_h - tube_w/2).set_stroke(width=0).set_fill(liquid_color, 0.7)
            liq_body.align_to(liq_base.get_center(), DOWN)
            liquid = VGroup(liq_base, liq_body)
            # Label
            label = Text(label_text, font_size=24, color=WHITE).next_to(glass, DOWN, buff=0.4)
            return VGroup(glass, liquid, label), liquid
        # 1. Setup Base Test Tube (ORIGIN)
        # Initial color is soapy water (Light Grey/Teal)
        base_group, base_liquid = create_test_tube(GREY_A, "Base (Soapy Water)")
        base_group.move_to(ORIGIN)
        # Animation: Fade In Base Tube
        self.play(FadeIn(base_group), run_time=1.5)
        # 2. Add Methyl Orange Drops
        # Create a drop appearing above
        drop_start = base_group.get_top() + UP * 1.5
        drop = Dot(point=drop_start, color=ORANGE, radius=0.12)
        # Animate Drop Falling
        self.play(FadeIn(drop, shift=DOWN*0.2), run_time=0.4)
        self.play(
            drop.animate.move_to(base_liquid.get_top() + DOWN*0.5),
            run_time=0.8,
            rate_func=linear
        )
        self.play(FadeOut(drop), run_time=0.1)
        # 3. Chemical Reaction: Color Change to Yellow
        self.play(
            base_liquid.animate.set_fill(YELLOW),
            run_time=1.5
        )
        # 4. Split Screen Comparison (Acid vs Base)
        # Create Acid Tube (Red) for comparison
        acid_group, acid_liquid = create_test_tube(RED, "Acid")
        acid_group.move_to(LEFT * 3.5)
        # Move Base to Right and Fade In Acid at Left
        self.play(
            base_group.animate.move_to(RIGHT * 3.5),
            FadeIn(acid_group, shift=RIGHT),
            run_time=2.0
        )
        # 5. Text Overlay
        # MathTex for the rule
        rule_text = MathTex(
            r"\text{Base} + \text{Methyl Orange} \rightarrow \text{YELLOW}",
            color=YELLOW
        ).scale(1.2).to_edge(UP, buff=1.0)
        # Telugu translation (using Text for unicode support)
        telugu_text = Text("క్షారం = పసుపు", font_size=36, color=YELLOW).next_to(rule_text, DOWN)
        self.play(Write(rule_text), run_time=2.0)
        self.play(FadeIn(telugu_text), run_time=1.0)
        # 6. Hold for narration
        self.wait(4.6)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.916
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
