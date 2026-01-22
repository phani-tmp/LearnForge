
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
                # Scene 5: Chemical Properties of Acids: Reaction with Metals (Hydrogen Gas Test) - Part 5
        # Create separation line
        separator = Line(start=UP * 3.5, end=DOWN * 3.5, color=GREY).set_opacity(0.5)
        # --- LEFT SIDE: COPPER BOWL (THE PROBLEM) ---
        # Copper bowl geometry
        bowl_center = LEFT * 3.5 + DOWN * 0.5
        bowl_rim = Arc(radius=1.5, start_angle=PI, angle=PI, color=GOLD, stroke_width=8).move_to(bowl_center)
        # Shift rim up slightly so the center of the arc aligns with the liquid
        bowl_rim.shift(UP * 0.7) 
        # Initial Acid (Yellow/Sour stuff)
        acid_liquid = Sector(
            outer_radius=1.4, 
            start_angle=PI, 
            angle=PI, 
            color=YELLOW, 
            fill_opacity=0.8
        ).move_to(bowl_rim.get_bottom() + UP * 1.4)
        # Corroded Liquid (Greenish layer - Verdigris)
        corroded_liquid = Sector(
            outer_radius=1.4, 
            start_angle=PI, 
            angle=PI, 
            color=GREEN_D, 
            fill_opacity=0.9
        ).move_to(acid_liquid.get_center())
        # Bubbles to indicate reaction
        bubbles = VGroup(*[
            Circle(radius=0.05, color=WHITE, fill_opacity=0.5).move_to(
                acid_liquid.get_center() + np.array([np.random.uniform(-1, 1), np.random.uniform(-0.5, 0), 0])
            ) for _ in range(8)
        ])
        # Label for Left
        label_left_1 = MathTex(r"\text{Copper (Metal)}", color=GOLD).next_to(bowl_rim, UP)
        label_left_2 = MathTex(r"+ \text{Acid}", color=YELLOW).next_to(label_left_1, DOWN, buff=0.1)
        reaction_text = MathTex(r"\text{Toxic Compounds!}", color=GREEN).next_to(bowl_rim, DOWN, buff=0.5)
        # Red Cross
        red_cross = Cross(stroke_width=10, scale_factor=1.5).move_to(bowl_center)
        # Grouping Left
        left_scene = VGroup(bowl_rim, acid_liquid, label_left_1, label_left_2)
        # --- RIGHT SIDE: GLASS JAR (THE SOLUTION) ---
        # Jar Geometry
        jar_center = RIGHT * 3.5 + DOWN * 0.5
        jar_body = RoundedRectangle(corner_radius=0.3, height=3.0, width=2.0, color=WHITE, stroke_opacity=0.8).move_to(jar_center)
        jar_lid = Rectangle(height=0.3, width=2.2, color=GREY_B, fill_opacity=1, fill_color=GREY_C).next_to(jar_body, UP, buff=0)
        # Pickles (Red/Orange shapes inside)
        pickles = VGroup()
        for _ in range(12):
            p = Ellipse(width=0.4, height=0.3, color=RED_E, fill_opacity=0.9, fill_color=RED)
            p.move_to(jar_center + np.array([np.random.uniform(-0.7, 0.7), np.random.uniform(-1.2, 1.0), 0]))
            p.rotate(np.random.uniform(0, PI))
            pickles.add(p)
        # Glass reflection
        glass_glare = Line(start=jar_body.get_corner(UL) + RIGHT*0.2 + DOWN*0.2, end=jar_body.get_corner(DL) + RIGHT*0.2 + UP*0.5, color=WHITE, stroke_opacity=0.3, stroke_width=2)
        # Label for Right
        label_right = MathTex(r"\text{Glass/Ceramic}", color=BLUE_B).next_to(jar_lid, UP)
        safe_text = MathTex(r"\text{Safe Storage}", color=GREEN).next_to(jar_body, DOWN, buff=0.5)
        # Green Check
        green_check = MathTex(r"\checkmark", color=GREEN).scale(4).move_to(jar_center)
        # Grouping Right
        right_scene = VGroup(jar_body, pickles, jar_lid, glass_glare, label_right)
        # --- ANIMATION SEQUENCE ---
        # 1. Setup Scene (Split)
        self.play(Create(separator), run_time=1, rate_func=smooth)
        # 2. Show Left Side (Copper + Acid)
        self.play(
            Create(bowl_rim),
            FadeIn(acid_liquid),
            Write(label_left_1),
            run_time=2
        )
        self.play(FadeIn(label_left_2), run_time=1)
        # 3. The Chemical Reaction (Corrosion)
        # Transform yellow liquid to green, show bubbles, change label
        self.play(
            Transform(acid_liquid, corroded_liquid),
            FadeIn(bubbles, shift=UP*0.2),
            run_time=2.5,
            rate_func=linear
        )
        self.play(
            Write(reaction_text),
            Create(red_cross),
            FadeOut(bubbles), # Bubbles pop and disappear
            run_time=1.5
        )
        # 4. Show Right Side (Glass Jar)
        self.play(
            Create(jar_body),
            FadeIn(pickles),
            FadeIn(jar_lid),
            Create(glass_glare),
            Write(label_right),
            run_time=2.5,
            rate_func=smooth
        )
        # 5. Validation
        self.play(
            Write(safe_text),
            FadeIn(green_check, scale=0.5),
            run_time=1.5
        )
        # 6. Final Wait to fill time
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 12.452
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
