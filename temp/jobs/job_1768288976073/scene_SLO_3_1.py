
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
                # Scene 3: Chemical Indicators and the 'Blood from Lemon' Magic Trick - Part 1
        # 1. Setup Objects
        # Lemon (Yellow Ellipse)
        lemon_body = Ellipse(width=2.5, height=1.8, color=YELLOW, fill_opacity=1)
        lemon_pores = VGroup(*[
            Dot(point=lemon_body.get_center() + np.array([x, y, 0]), radius=0.02, color=GOLD)
            for x, y in zip(np.random.uniform(-1, 1, 10), np.random.uniform(-0.6, 0.6, 10))
        ])
        lemon = VGroup(lemon_body, lemon_pores).shift(LEFT * 2)
        # Knife (Blade + Handle)
        blade = Rectangle(width=0.2, height=1.5, color=GREY_A, fill_opacity=1, stroke_color=GREY)
        handle = Rectangle(width=0.4, height=0.8, color=MAROON_E, fill_opacity=1).next_to(blade, UP, buff=0)
        knife = VGroup(blade, handle).next_to(lemon, RIGHT, buff=1)
        # Methyl Orange Bottle
        bottle_body = Rectangle(width=1.2, height=1.5, color=WHITE, stroke_width=2)
        bottle_neck = Rectangle(width=0.5, height=0.6, color=WHITE, stroke_width=2).next_to(bottle_body, UP, buff=0)
        liquid_inside = Rectangle(width=1.1, height=0.8, color=ORANGE, fill_opacity=0.6).move_to(bottle_body.get_bottom()).shift(UP*0.1)
        label = Text("Methyl\nOrange", font_size=16, color=WHITE).move_to(bottle_body.get_center())
        bottle = VGroup(bottle_body, bottle_neck, liquid_inside, label).to_edge(RIGHT, buff=1)
        # 2. Intro Animation (0s - 3s)
        self.play(
            FadeIn(lemon, shift=UP),
            FadeIn(knife, shift=UP),
            FadeIn(bottle, shift=UP),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1)
        # 3. The Secret: Dipping the Knife (3s - 7s)
        # Move knife to bottle
        self.play(knife.animate.next_to(bottle_neck, UP, buff=0.1), run_time=1, rate_func=smooth)
        # Dip down
        self.play(knife.animate.shift(DOWN * 1.2), run_time=0.8, rate_func=linear)
        # Coat blade with Methyl Orange (Change color)
        self.play(blade.animate.set_color(ORANGE), run_time=0.4)
        # Lift up
        self.play(knife.animate.shift(UP * 1.2), run_time=0.8, rate_func=linear)
        self.wait(0.5)
        # 4. The Trick: Cutting the Lemon (7s - 12s)
        # Move bottle away, center the lemon
        self.play(
            FadeOut(bottle, shift=RIGHT),
            lemon.animate.move_to(ORIGIN + DOWN*0.5),
            knife.animate.move_to(ORIGIN + UP*1.5),
            run_time=1.5,
            rate_func=smooth
        )
        # Prepare "Blood" droplets
        droplets = VGroup(*[
            Circle(radius=0.08, color=RED, fill_opacity=0.9).move_to(lemon.get_center())
            for _ in range(6)
        ])
        # Cut action
        self.play(
            knife.animate.shift(DOWN * 2.5),
            run_time=1,
            rate_func=linear
        )
        # Create dripping effect
        # We animate the droplets appearing and falling
        drop_anims = []
        for i, drop in enumerate(droplets):
            # Randomize fall path slightly
            target = drop.get_center() + DOWN * 2.5 + RIGHT * np.random.uniform(-0.5, 0.5)
            drop_anims.append(
                drop.animate.move_to(target).set_opacity(0)
            )
        # Flash the lemon red at the cut site
        red_slash = Line(start=lemon.get_top(), end=lemon.get_bottom(), color=RED, stroke_width=8)
        self.play(
            Create(red_slash),
            FadeIn(droplets, run_time=0.2),
            *drop_anims,
            run_time=2,
            rate_func=linear
        )
        # 5. Scientific Explanation (12s - 16s)
        # Move visual to left, show equation on right
        visual_group = VGroup(lemon, knife, red_slash)
        equation = MathTex(
            r"\text{Citric Acid}", r"+", r"\text{Methyl Orange}", r"\rightarrow", r"\text{Red Liquid}"
        ).scale(0.8)
        # Color coding
        equation[0].set_color(YELLOW)  # Citric Acid
        equation[2].set_color(ORANGE)  # Methyl Orange
        equation[4].set_color(RED)     # Red Liquid
        self.play(
            visual_group.animate.scale(0.7).to_edge(LEFT),
            Write(equation),
            run_time=2,
            rate_func=smooth
        )
        # Arrange equation properly on the right
        self.play(equation.animate.next_to(visual_group, RIGHT, buff=0.5), run_time=1)
        # 6. Conclusion Text (16s - 18.6s)
        final_text = Text("Science, Not Magic!", font_size=48, color=TEAL).to_edge(UP)
        bg_rect = Rectangle(width=14, height=2, color=BLACK, fill_opacity=0.8).move_to(final_text)
        self.play(
            FadeIn(bg_rect),
            Write(final_text),
            run_time=1.5,
            rate_func=smooth
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 18.668
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
