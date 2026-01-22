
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
        # ASSETS SETUP
        # ---------------------------------------------------------
        # 1. The Beaker (Glass)
        # Using Lines to create a U-shape beaker
        beaker_width = 2.5
        beaker_height = 3.5
        beaker_outline = VGroup(
            Line(start=UL * beaker_width/2 + UP * beaker_height/2, end=DL * beaker_width/2 + DOWN * beaker_height/2), # Left wall
            Line(start=DL * beaker_width/2 + DOWN * beaker_height/2, end=DR * beaker_width/2 + DOWN * beaker_height/2), # Bottom
            Line(start=DR * beaker_width/2 + DOWN * beaker_height/2, end=UR * beaker_width/2 + UP * beaker_height/2)  # Right wall
        ).set_color(WHITE).set_stroke(width=4)
        # 2. The Liquid (Lemon Juice)
        liquid_height = 2.0
        liquid = Rectangle(
            width=beaker_width - 0.1, 
            height=liquid_height,
            color=YELLOW,
            fill_opacity=0.6, # Semi-transparent to see strip inside
            stroke_width=0
        )
        liquid.move_to(beaker_outline.get_bottom() + UP * 0.05, aligned_edge=DOWN)
        # Label for the liquid
        liquid_label = Text("Lemon Juice (Acid)", font_size=24, color=YELLOW)
        liquid_label.next_to(beaker_outline, DOWN)
        # 3. The Litmus Strip
        # We split the strip into two parts: Top (stays Blue) and Bottom (turns Red)
        # This allows us to animate the color change of just the wet part easily.
        strip_width = 0.6
        strip_total_height = 3.5
        wet_height = 1.5 # The part that will get dipped
        top_strip = Rectangle(width=strip_width, height=strip_total_height - wet_height, color=BLUE, fill_opacity=1)
        bottom_strip = Rectangle(width=strip_width, height=wet_height, color=BLUE, fill_opacity=1)
        # Align bottom strip below top strip
        bottom_strip.next_to(top_strip, DOWN, buff=0)
        # Group them to move together
        litmus_strip = VGroup(top_strip, bottom_strip)
        litmus_strip.move_to(beaker_outline.get_top() + UP * 2) # Start position above glass
        # 4. The Hand (Geometric Representation)
        # A simple rounded rectangle representing a grip
        hand_grip = RoundedRectangle(corner_radius=0.2, width=1.2, height=0.8, color=GREY_B, fill_opacity=1)
        hand_grip.move_to(top_strip.get_top())
        # Group hand with strip
        hand_and_strip = VGroup(hand_grip, litmus_strip)
        # 5. Text / Formulas
        # MathTex for the chemical rule
        rule_text = MathTex(r"\text{Blue Litmus} + \text{Acid} \rightarrow \text{Red}", color=WHITE)
        rule_text.to_edge(UP)
        summary_text = Text("Acid turns Blue Litmus Red", font_size=36, color=RED)
        summary_text.next_to(rule_text, DOWN)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE (Total ~13 seconds)
        # ---------------------------------------------------------
        # 1. Setup Scene (2s)
        self.play(
            Create(beaker_outline),
            FadeIn(liquid),
            Write(liquid_label),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(0.5)
        # 2. Introduce the Blue Litmus (1.5s)
        self.play(
            FadeIn(hand_and_strip, shift=DOWN),
            run_time=1.5,
            rate_func=smooth
        )
        # 3. Dipping Action (2s)
        # Move the strip down so the 'bottom_strip' is fully submerged
        dip_distance = 2.5
        self.play(
            hand_and_strip.animate.shift(DOWN * dip_distance),
            run_time=2,
            rate_func=smooth
        )
        # 4. The Reaction (Color Change) (2s)
        # Change the bottom_strip color to RED while inside the liquid
        self.play(
            bottom_strip.animate.set_color(RED),
            run_time=1.5,
            rate_func=linear # Linear looks more like a chemical soaking process
        )
        self.wait(0.5)
        # 5. Lift Action (2s)
        # Pull the strip back up to reveal the change
        self.play(
            hand_and_strip.animate.shift(UP * dip_distance),
            run_time=2,
            rate_func=smooth
        )
        # 6. Conclusion / Rule (3.5s)
        # Move the beaker away slightly or just fade in text over it (using background rectangle for contrast if needed)
        # We will just put text at top
        self.play(
            Write(rule_text),
            run_time=1.5
        )
        self.play(
            FadeIn(summary_text, shift=UP),
            run_time=1.0
        )
        # Final pause to fill the time to ~13.148s
        self.wait(1.148)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.148
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
