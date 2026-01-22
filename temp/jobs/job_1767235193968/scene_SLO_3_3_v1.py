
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
        # ----------------
        # Beaker Construction
        beaker_width = 3.0
        beaker_height = 4.0
        # Using a path for the beaker to have an open top
        beaker_outline = VGroup(
            Line(start=UL, end=DL),
            Line(start=DL, end=DR),
            Line(start=DR, end=UR)
        ).set_stroke(WHITE, 4)
        beaker_outline.arrange(RIGHT, buff=0).set_width(beaker_width).set_height(beaker_height)
        beaker_outline.shift(DOWN * 0.5)
        # Lemon Juice (Liquid)
        # Filling the bottom 60% of the beaker
        liquid_height = beaker_height * 0.6
        lemon_juice = Rectangle(
            width=beaker_width - 0.1, 
            height=liquid_height
        )
        lemon_juice.set_stroke(width=0)
        lemon_juice.set_fill(YELLOW, opacity=0.6)
        lemon_juice.move_to(beaker_outline.get_bottom(), aligned_edge=DOWN).shift(UP * 0.05)
        # Label for Juice
        juice_label = MathTex(r"\text{Lemon Juice (Acid)}")
        juice_label.scale(0.8)
        juice_label.next_to(beaker_outline, DOWN)
        # Litmus Paper Construction
        # We split the paper into top (dry) and bottom (wet) sections to animate the color change cleanly
        paper_width = 0.6
        paper_height = 3.5
        # The part that will stay dry
        paper_top = Rectangle(width=paper_width, height=paper_height/2)
        paper_top.set_fill(BLUE, opacity=1).set_stroke(WHITE, 1)
        # The part that will get wet and change color
        paper_bottom = Rectangle(width=paper_width, height=paper_height/2)
        paper_bottom.set_fill(BLUE, opacity=1).set_stroke(WHITE, 1) # Starts Blue
        # Align them to form one strip
        paper_bottom.next_to(paper_top, DOWN, buff=0)
        # Simple "Hand/Gripper" representation (Grey block holding the paper)
        gripper = RoundedRectangle(corner_radius=0.1, width=1.2, height=0.5)
        gripper.set_fill(GREY, opacity=1).set_stroke(WHITE, 1)
        gripper.move_to(paper_top.get_top())
        # Group the litmus assembly
        litmus_assembly = VGroup(paper_top, paper_bottom, gripper)
        litmus_assembly.move_to(beaker_outline.get_top() + UP * 2.5) # Start above beaker
        # Result Text
        result_text = MathTex(
            r"\text{Blue Litmus } \rightarrow \text{ Red}",
            r" = ",
            r"\text{Acid (Amlam)}"
        )
        result_text[0].set_color(BLUE)
        # Manually setting the "Red" part of the first substring to Red is tricky with indices, 
        # so we color the whole first part Blue, then override specific logic or just keep it simple.
        # Let's style it better:
        result_text_styled = MathTex(
            r"\text{Blue}", r"\rightarrow", r"\text{Red}", r"=", r"\text{Acid}"
        )
        result_text_styled[0].set_color(BLUE)
        result_text_styled[2].set_color(RED)
        result_text_styled[4].set_color(YELLOW)
        result_text_styled.to_edge(UP)
        # 2. ANIMATION SEQUENCE (Total ~21s)
        # ----------------------------------
        # Phase 1: Intro Beaker (4s)
        self.play(
            Create(beaker_outline),
            FadeIn(lemon_juice),
            run_time=2,
            rate_func=smooth
        )
        self.play(Write(juice_label), run_time=2)
        # Phase 2: Enter Litmus Paper (3s)
        self.play(
            FadeIn(litmus_assembly, shift=DOWN),
            run_time=3,
            rate_func=smooth
        )
        # Phase 3: Dip into Liquid (3s)
        # Calculate distance to dip so bottom half is submerged
        dip_distance = DOWN * 3.5
        self.play(
            litmus_assembly.animate.shift(dip_distance),
            run_time=3,
            rate_func=linear
        )
        # Phase 4: Chemical Reaction / Color Change (3s)
        # Change the bottom rectangle to Red
        self.play(
            paper_bottom.animate.set_fill(RED),
            run_time=3,
            rate_func=smooth
        )
        # Phase 5: Lift Up (3s)
        self.play(
            litmus_assembly.animate.shift(UP * 2.5),
            run_time=3,
            rate_func=smooth
        )
        # Phase 6: Conclusion Text (5s)
        self.play(
            Write(result_text_styled),
            run_time=3
        )
        self.wait(2)
        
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
