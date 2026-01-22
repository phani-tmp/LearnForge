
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
                # 1. SETUP SPLIT SCREEN
        divider = Line(UP * 4, DOWN * 4, color=WHITE).set_stroke(width=2)
        # Titles
        title_left = Text("Chemical Fertilizers", font_size=32, color=RED).move_to(UL + RIGHT * 3.5 + DOWN * 0.5)
        title_right = Text("Organic Manure", font_size=32, color=GREEN).move_to(UR + LEFT * 3.5 + DOWN * 0.5)
        # Soil Bases
        # Left Soil (Will turn acidic/dry)
        soil_left = Rectangle(width=7, height=3, color=MAROON_E, fill_opacity=1)
        soil_left.move_to(DL * 1.5 + DOWN * 1.5) # Positioned bottom left
        # Right Soil (Will stay healthy)
        soil_right = Rectangle(width=7, height=3, color=MAROON_E, fill_opacity=1)
        soil_right.move_to(DR * 1.5 + DOWN * 1.5) # Positioned bottom right
        # Grouping for clean entry
        scene_setup = VGroup(divider, title_left, title_right, soil_left, soil_right)
        self.play(FadeIn(scene_setup), run_time=1.5)
        # 2. LEFT SIDE: CHEMICAL FERTILIZERS
        # Visual: Bag of fertilizer
        bag = VGroup(
            Rectangle(width=1, height=1.2, color=WHITE, fill_opacity=0.2),
            Text("NPK", font_size=20)
        ).move_to(soil_left.get_top() + UP * 1.5)
        self.play(FadeIn(bag, shift=DOWN), run_time=1)
        # Visual: Particles falling
        particles = VGroup(*[
            Dot(point=bag.get_bottom() + np.array([np.random.uniform(-0.4, 0.4), 0, 0]), 
                color=YELLOW, radius=0.05)
            for _ in range(15)
        ])
        self.play(
            particles.animate(rate_func=linear).shift(DOWN * 1.8),
            run_time=1.5
        )
        self.play(FadeOut(particles), FadeOut(bag), run_time=0.5)
        # Visual: Soil turning Acidic (Reddish) and Cracking
        # Chemistry Hint: H+ ions appearing
        acid_ions = VGroup(*[
            MathTex(r"H^+", color=RED_A, font_size=24).move_to(soil_left.get_center() + np.array([np.random.uniform(-2, 2), np.random.uniform(-1, 1), 0]))
            for _ in range(4)
        ])
        cracks = VGroup(
            Line(soil_left.get_left() + RIGHT, soil_left.get_left() + RIGHT*2 + DOWN*0.5, color=BLACK, stroke_width=3),
            Line(soil_left.get_right() + LEFT, soil_left.get_right() + LEFT*2 + UP*0.5, color=BLACK, stroke_width=3),
            Line(soil_left.get_center(), soil_left.get_center() + UL*0.5, color=BLACK, stroke_width=3)
        )
        self.play(
            soil_left.animate.set_color(RED_E), # Represents acidity/dryness
            Create(cracks),
            FadeIn(acid_ions),
            run_time=2.5
        )
        # 3. RIGHT SIDE: ORGANIC MANURE
        # Visual: Manure clumps falling
        manure_clumps = VGroup(*[
            Circle(radius=0.1, color=ORANGE, fill_opacity=0.8).move_to(soil_right.get_top() + UP * 2 + np.array([np.random.uniform(-2, 2), np.random.uniform(0, 1), 0]))
            for _ in range(8)
        ])
        self.play(
            manure_clumps.animate(rate_func=linear).move_to(soil_right.get_center()),
            run_time=1.5
        )
        # Visual: Mixing into soil (Soil becomes rich dark brown)
        self.play(
            FadeOut(manure_clumps),
            soil_right.animate.set_color(DARK_BROWN), # Richer color
            run_time=1
        )
        # 4. PLANT GROWTH COMPARISON
        # Left Plant (Weak)
        plant_left_stem = Line(soil_left.get_top(), soil_left.get_top() + UP * 1, color=GREEN_E, stroke_width=4)
        plant_left_leaf = Ellipse(width=0.3, height=0.1, color=GREEN_E, fill_opacity=1).move_to(plant_left_stem.get_end()).rotate(-PI/4)
        plant_left = VGroup(plant_left_stem, plant_left_leaf)
        # Wither animation setup
        plant_left_withered = VGroup(
            Line(soil_left.get_top(), soil_left.get_top() + UR * 0.8, color=YELLOW_E, stroke_width=4),
            Ellipse(width=0.3, height=0.1, color=YELLOW_E, fill_opacity=1).move_to(soil_left.get_top() + UR * 0.8).rotate(-PI/2)
        )
        # Right Plant (Healthy)
        plant_right_stem_start = Line(soil_right.get_top(), soil_right.get_top(), color=GREEN)
        plant_right_stem_end = Line(soil_right.get_top(), soil_right.get_top() + UP * 2.5, color=GREEN, stroke_width=6)
        leaves_right = VGroup(
            Ellipse(width=0.5, height=0.2, color=GREEN, fill_opacity=1).move_to(plant_right_stem_end.get_end() + DL * 0.2).rotate(PI/4),
            Ellipse(width=0.5, height=0.2, color=GREEN, fill_opacity=1).move_to(plant_right_stem_end.get_end() + DR * 0.2).rotate(-PI/4),
            Ellipse(width=0.4, height=0.15, color=GREEN, fill_opacity=1).move_to(plant_right_stem_end.get_center()).rotate(PI/6)
        )
        plant_right_full = VGroup(plant_right_stem_end, leaves_right)
        # Animate Growth
        self.play(
            Create(plant_left),
            Create(plant_right_stem_start),
            run_time=1
        )
        # Transform to final states
        self.play(
            ReplacementTransform(plant_left, plant_left_withered),
            Transform(plant_right_stem_start, plant_right_full),
            run_time=2.5,
            rate_func=smooth
        )
        # 5. FINAL TEXT OVERLAY
        # "Use Organic Manure"
        final_text = Text("Use Organic Manure", font_size=36, color=YELLOW).move_to(UP * 2.5)
        final_box = SurroundingRectangle(final_text, color=YELLOW, buff=0.2)
        check_mark = MathTex(r"\checkmark", color=GREEN, font_size=64).move_to(soil_right.get_center())
        self.play(
            FadeIn(final_text),
            Create(final_box),
            FadeIn(check_mark),
            run_time=1.5
        )
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.98
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
