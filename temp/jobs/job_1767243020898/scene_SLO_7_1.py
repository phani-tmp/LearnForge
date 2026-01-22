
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
                # Scene 7: Acid Rain: Causes, Effects on Monuments, and Local Examples (Visakhapatnam) - Part 1
        # Duration: ~11.348 seconds
        # Create the cloud shape
        cloud_parts = VGroup(
            Circle(radius=0.8, color=GREY_C).set_opacity(0.8).set_fill(GREY_C, opacity=0.8).shift(LEFT * 1.5),
            Circle(radius=1.0, color=GREY_C).set_opacity(0.8).set_fill(GREY_C, opacity=0.8).shift(LEFT * 0.5 + UP * 0.2),
            Circle(radius=0.9, color=GREY_C).set_opacity(0.8).set_fill(GREY_C, opacity=0.8).shift(RIGHT * 0.5 + UP * 0.1),
            Circle(radius=0.7, color=GREY_C).set_opacity(0.8).set_fill(GREY_C, opacity=0.8).shift(RIGHT * 1.5),
            Circle(radius=0.8, color=GREY_C).set_opacity(0.8).set_fill(GREY_C, opacity=0.8).shift(DOWN * 0.3)
        )
        cloud = VGroup(*cloud_parts) # Ensure flattened VGroup
        cloud.move_to(UP * 3)
        # Telugu Title
        # Note: Ensure a compatible font is installed for Telugu, or Manim may render squares. 
        # Using standard Text class.
        title_text = Text("ఆమ్ల వర్షం", font_size=48, color=BLUE).next_to(cloud, DOWN)
        # Raindrops logic
        raindrops = VGroup()
        for _ in range(30):
            x_pos = random.uniform(-2, 2)
            y_pos = random.uniform(1.5, 2.5)
            line = Line(
                start=ORIGIN, 
                end=UP * 0.3, 
                color=BLUE_B, 
                stroke_width=2
            )
            line.move_to([x_pos, y_pos, 0])
            raindrops.add(line)
        # Chemical Formulas (MathTex required)
        # Carbonic Acid
        formula_1 = MathTex(r"H_2CO_3", color=YELLOW).scale(0.8)
        formula_1.move_to(LEFT * 3 + UP * 1)
        # Sulphuric Acid
        formula_2 = MathTex(r"H_2SO_4", color=RED).scale(0.8)
        formula_2.move_to(RIGHT * 3 + UP * 0.5)
        # Nitric Acid
        formula_3 = MathTex(r"HNO_3", color=GREEN).scale(0.8)
        formula_3.move_to(LEFT * 3 + DOWN * 1)
        # Animation Sequence
        self.play(
            FadeIn(cloud, shift=DOWN),
            Write(title_text),
            run_time=2.0,
            rate_func=smooth
        )
        # Start Rain Animation using an updater for continuous flow
        def rain_updater(mob, dt):
            mob.shift(DOWN * 4 * dt)
            # Reset raindrop if it goes off screen
            if mob.get_y() < -3.5:
                x_new = random.uniform(-2, 2)
                y_new = random.uniform(2, 2.5)
                mob.move_to([x_new, y_new, 0])
        # Add drops to scene and attach updater
        self.add(raindrops)
        for drop in raindrops:
            drop.add_updater(rain_updater)
        # Narration sync: "Ordinary rain water mixes with..."
        self.wait(1.0)
        # Reveal Carbonic Acid
        self.play(
            FadeIn(formula_1, shift=RIGHT),
            run_time=1.5,
            rate_func=linear
        )
        self.wait(1.0)
        # Reveal Sulphuric Acid
        self.play(
            FadeIn(formula_2, shift=LEFT),
            run_time=1.5,
            rate_func=linear
        )
        self.wait(1.0)
        # Reveal Nitric Acid
        self.play(
            FadeIn(formula_3, shift=RIGHT),
            run_time=1.5,
            rate_func=linear
        )
        # Continue rain for remaining time to match ~11.3s
        self.wait(1.8)
        # Clean up updaters before leaving scene (good practice)
        for drop in raindrops:
            drop.remove_updater(rain_updater)
        self.play(FadeOut(VGroup(cloud, title_text, raindrops, formula_1, formula_2, formula_3)))
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.348
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
