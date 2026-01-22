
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
        # ASSETS & SHAPES
        # ---------------------------------------------------------
        # 1. Soap Bar Visual
        soap_body = RoundedRectangle(
            height=1.2, width=2.0, corner_radius=0.4, 
            color=PINK, fill_opacity=0.8
        )
        soap_label = Text("Soap", font_size=20, color=WHITE).move_to(soap_body)
        soap_group = VGroup(soap_body, soap_label)
        # Bubbles (for the washing effect)
        bubbles = VGroup()
        for _ in range(15):
            r = random.uniform(0.05, 0.15)
            b = Circle(radius=r, color=WHITE, stroke_width=1, fill_opacity=0.3)
            # Random positions around the soap
            b.move_to(soap_body.get_center() + np.array([
                random.uniform(-1.2, 1.2),
                random.uniform(-0.8, 0.8),
                0
            ]))
            bubbles.add(b)
        # 2. Glass Cleaner Visual (Spray Bottle)
        bottle_body = RoundedRectangle(height=1.5, width=1.0, corner_radius=0.2, color=BLUE, fill_opacity=0.6)
        bottle_neck = Rectangle(height=0.4, width=0.3, color=WHITE).next_to(bottle_body, UP, buff=0)
        bottle_head = Polygon(
            [-0.3, 0, 0], [0.3, 0, 0], [0.2, 0.3, 0], [-0.4, 0.3, 0],
            color=WHITE, fill_opacity=1
        ).next_to(bottle_neck, UP, buff=0)
        spray_trigger = Line(bottle_neck.get_center(), bottle_neck.get_center() + LEFT*0.4, color=RED, stroke_width=4)
        glass_cleaner_group = VGroup(bottle_body, bottle_neck, bottle_head, spray_trigger)
        # 3. Lime Water Visual (Beaker)
        beaker_body = VGroup(
            Line(UL, DL), Line(DL, DR), Line(DR, UR)
        ).scale(0.8).set_color(WHITE)
        liquid = Rectangle(height=1.0, width=1.6, color=GREEN_A, fill_opacity=0.4).move_to(beaker_body, DOWN).shift(UP*0.1)
        lime_water_group = VGroup(beaker_body, liquid)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # --- Phase 1: Slippery/Soapy Sensation (0s - 4s) ---
        # Narration: "Mari sabbu ni muttukunte jarunattuga untundi kada?"
        self.play(FadeIn(soap_group), run_time=1)
        # Simulate "rubbing" and bubbles appearing
        self.play(
            soap_group.animate.shift(RIGHT*0.2),
            FadeIn(bubbles, lag_ratio=0.1),
            rate_func=linear,
            run_time=0.5
        )
        self.play(
            soap_group.animate.shift(LEFT*0.4),
            bubbles.animate.shift(UP*0.2 + RIGHT*0.1),
            rate_func=linear,
            run_time=0.5
        )
        self.play(
            soap_group.animate.move_to(ORIGIN),
            FadeOut(bubbles),
            run_time=0.5
        )
        # Text: Soapy to touch
        prop_text = Text("Slippery to touch", font_size=36, color=YELLOW).to_edge(UP)
        self.play(Write(prop_text), run_time=1)
        self.wait(0.5)
        # --- Phase 2: Definition of Bases (4s - 8s) ---
        # Narration: "Ila jarudu gunam unna vatini 'Bases' leda 'Ksharalu' antaru."
        base_text = Text("Bases / Ksharalu", font_size=42, color=TEAL).move_to(prop_text)
        self.play(
            ReplacementTransform(prop_text, base_text),
            run_time=1.5
        )
        # Show chemical formula for Soap to emphasize chemistry
        soap_formula = MathTex(r"\text{NaOH}").next_to(soap_group, DOWN)
        self.play(Write(soap_formula), run_time=1)
        # --- Phase 3: Examples (8s - 12.74s) ---
        # Narration: "Veetini manam glass cleaners mariyu soaps lo chustam."
        # Arrange items: Soap (Left), Glass Cleaner (Center), Lime Water (Right)
        # Move Soap to Left
        target_soap_pos = LEFT * 4
        self.play(
            VGroup(soap_group, soap_formula).animate.move_to(target_soap_pos),
            run_time=1
        )
        # Position other items
        glass_cleaner_group.move_to(ORIGIN)
        lime_water_group.move_to(RIGHT * 4)
        # Labels and Formulas
        gc_label = Text("Glass Cleaner", font_size=24).next_to(glass_cleaner_group, UP)
        gc_formula = MathTex(r"\text{NH}_4\text{OH}").next_to(glass_cleaner_group, DOWN)
        lw_label = Text("Lime Water", font_size=24).next_to(lime_water_group, UP)
        lw_formula = MathTex(r"\text{Ca(OH)}_2").next_to(lime_water_group, DOWN)
        # Reveal Glass Cleaner
        self.play(
            FadeIn(glass_cleaner_group, shift=UP),
            Write(gc_label),
            run_time=1
        )
        self.play(Write(gc_formula), run_time=0.5)
        # Reveal Lime Water
        self.play(
            FadeIn(lime_water_group, shift=UP),
            Write(lw_label),
            run_time=1
        )
        self.play(Write(lw_formula), run_time=0.5)
        # Final emphasis on the group
        bases_group_rect = SurroundingRectangle(
            VGroup(soap_group, glass_cleaner_group, lime_water_group, gc_formula, lw_formula, soap_formula),
            color=TEAL, buff=0.2
        )
        self.play(Create(bases_group_rect), run_time=1)
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.74
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
