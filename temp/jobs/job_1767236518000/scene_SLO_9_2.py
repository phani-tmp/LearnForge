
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
                # Scene 9: Uses of Acids, Bases, and Salts in Daily Life - Part 2
        # Duration: ~16.82 seconds
        # 1. Setup Title
        title = MathTex(r"\text{Acids in Daily Life: Cooking}").scale(0.9).to_edge(UP)
        underline = Line(LEFT, RIGHT, color=YELLOW).next_to(title, DOWN).scale(0.5)
        # 2. Create the Pulihora (Tamarind Rice) Dish Visualization
        # Using a semi-circle for the bowl and dots for rice
        bowl = Arc(start_angle=PI, angle=PI, radius=2.5, color=WHITE, stroke_width=4).shift(DOWN * 1.5)
        bowl_top = Line(bowl.get_start(), bowl.get_end(), color=WHITE, stroke_width=2)
        # Create "Rice" inside the bowl using random dots
        rice_grains = VGroup()
        for _ in range(150):
            x = random.uniform(-2.2, 2.2)
            y = random.uniform(-1.5, 0)
            # Filter points to stay inside the bowl roughly
            if x**2 + (y + 1.5)**2 < 2.3**2 and y < -1.5:
                dot = Dot(point=[x, y, 0], radius=0.08, color=GOLD)
                rice_grains.add(dot)
        dish_group = VGroup(bowl, bowl_top, rice_grains)
        # 3. Tamarind Representation (Tartaric Acid)
        # Abstract shape for tamarind
        tamarind_shape = VGroup(
            Ellipse(width=1.2, height=0.6, color=MAROON, fill_opacity=1),
            Ellipse(width=1.0, height=0.5, color=MAROON, fill_opacity=1).shift(RIGHT*0.4 + DOWN*0.1),
            Ellipse(width=0.9, height=0.5, color=MAROON, fill_opacity=1).shift(LEFT*0.4 + DOWN*0.1)
        ).move_to(UL * 2 + UP * 0.5)
        tamarind_arrow = Arrow(start=tamarind_shape.get_bottom(), end=bowl.get_top() + LEFT, color=MAROON)
        tamarind_label = MathTex(r"\text{Tamarind}", color=MAROON).next_to(tamarind_shape, UP, buff=0.1).scale(0.7)
        tartaric_text = MathTex(r"\text{Tartaric Acid } (C_4H_6O_6)", color=WHITE).next_to(tamarind_label, UP, buff=0.1).scale(0.6)
        # 4. Lemon Representation (Citric Acid)
        # Semi-circle wedge
        lemon_shape = AnnularSector(
            inner_radius=0, outer_radius=0.8, angle=PI, start_angle=PI, color=YELLOW, fill_opacity=0.9
        ).move_to(UR * 2 + UP * 0.5)
        lemon_arrow = Arrow(start=lemon_shape.get_bottom(), end=bowl.get_top() + RIGHT, color=YELLOW)
        lemon_label = MathTex(r"\text{Lemon}", color=YELLOW).next_to(lemon_shape, UP, buff=0.1).scale(0.7)
        citric_text = MathTex(r"\text{Citric Acid } (C_6H_8O_7)", color=WHITE).next_to(lemon_label, UP, buff=0.1).scale(0.6)
        # Droplets for lemon juice
        droplet_start = lemon_shape.get_bottom()
        droplets = VGroup(*[
            Circle(radius=0.05, color=YELLOW, fill_opacity=0.8).move_to(droplet_start)
            for _ in range(5)
        ])
        # 5. Animation Sequence
        # 0-2s: Intro and Dish
        self.play(Write(title), Create(underline), run_time=1.5, rate_func=smooth)
        self.play(FadeIn(dish_group, shift=UP), run_time=1.5, rate_func=smooth)
        # 2-7s: Tamarind / Tartaric Acid
        self.play(
            FadeIn(tamarind_shape, shift=RIGHT),
            Write(tamarind_label),
            run_time=1.5
        )
        self.play(Write(tartaric_text), run_time=1.5)
        self.play(
            GrowArrow(tamarind_arrow),
            tamarind_shape.animate.scale(0.9), # Subtle pulse
            run_time=1.5
        )
        # 7-12s: Lemon / Citric Acid
        self.play(
            FadeIn(lemon_shape, shift=LEFT),
            Write(lemon_label),
            run_time=1.5
        )
        self.play(Write(citric_text), run_time=1.5)
        # Squeezing animation (droplets falling)
        self.play(GrowArrow(lemon_arrow), run_time=1.0)
        for i, drop in enumerate(droplets):
            target = bowl.get_center() + np.array([0.5 + (i*0.1), 0.5, 0])
            self.play(
                MoveAlongPath(drop, Line(droplet_start, target)),
                run_time=0.4,
                rate_func=linear
            )
            self.remove(drop) # Disappear into food
        # 12-16.8s: Taste/Flavor Visualization and Conclusion
        # Make the rice glow/wiggle to indicate added flavor
        flavor_glow = rice_grains.animate.set_color(ORANGE).scale(1.1)
        taste_text = MathTex(r"\text{Taste Enhanced!}", color=GOLD).scale(0.8).move_to(DOWN * 3)
        self.play(flavor_glow, run_time=2.0, rate_func=smooth)
        self.play(Write(taste_text), run_time=1.5)
        # Hold for narration finish
        self.wait(1.3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 16.82
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
