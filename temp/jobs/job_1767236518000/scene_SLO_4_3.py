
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
                # --- SCENE SETUP ---
        # Visual Style: Clean, geometric, 3b1b style
        # 1. CREATE OBJECTS
        # The Lemon (Geometric abstraction)
        lemon_body = Ellipse(width=2.5, height=1.8, color=YELLOW, fill_opacity=1)
        lemon_pores = VGroup(*[
            Dot(point=lemon_body.get_center() + np.array([x, y, 0]), radius=0.02, color=GOLD)
            for x, y in [(-0.5, 0.2), (0.3, -0.3), (0.6, 0.1), (-0.2, -0.4), (0, 0.5)]
        ])
        lemon = VGroup(lemon_body, lemon_pores).move_to(DOWN * 1)
        # The Knife (Geometric abstraction)
        handle = Rectangle(width=0.4, height=1.2, color=MAROON, fill_opacity=1).set_stroke(color=WHITE, width=1)
        blade = Polygon(
            [-0.15, 0, 0], [0.15, 0, 0], [0.05, -2.0, 0], [-0.05, -2.0, 0],
            color=GREY_C, fill_opacity=0.9
        ).set_stroke(color=WHITE, width=1)
        # The Secret Coating (Methyl Orange)
        blade_coating = blade.copy().set_color(ORANGE).set_stroke(color=ORANGE, width=6, opacity=0.6)
        knife_group = VGroup(handle, blade, blade_coating).arrange(DOWN, buff=0)
        knife_group.move_to(UP * 2) # Start position above lemon
        # The "Blood" (Reaction Product)
        # Pre-creating drops that will appear later
        drops = VGroup(*[
            Circle(radius=0.08, color=RED, fill_opacity=0.8).move_to(lemon.get_center() + DOWN * 0.2)
            for _ in range(3)
        ])
        # Labels and Text
        reaction_eq = MathTex(
            r"\text{Citric Acid} + \text{Methyl Orange} \rightarrow \text{Red Color}"
        ).scale(0.8)
        # Coloring the equation for educational value
        reaction_eq.set_color_by_tex("Citric Acid", YELLOW)
        reaction_eq.set_color_by_tex("Methyl Orange", ORANGE)
        reaction_eq.set_color_by_tex("Red Color", RED)
        slogan_en = Text("Science, not Magic!", font_size=36, color=WHITE)
        slogan_te = Text("ఇది మ్యాజిక్ కాదు, సైన్స్!", font_size=32, color=YELLOW) # Note: Telugu rendering depends on system fonts
        slogan_group = VGroup(slogan_en, slogan_te).arrange(DOWN)
        # --- ANIMATION SEQUENCE (Total ~21s) ---
        # 1. Intro: Show Lemon and Knife (0s - 3s)
        self.play(
            FadeIn(lemon, shift=UP),
            FadeIn(knife_group, shift=DOWN),
            run_time=2
        )
        self.wait(1)
        # 2. The Trick: Cutting the Lemon (3s - 8s)
        # Move knife down
        self.play(
            knife_group.animate.move_to(lemon.get_center()),
            rate_func=smooth,
            run_time=1.5
        )
        # Show "Blood" dripping
        drops.arrange(DOWN, buff=0.2).next_to(lemon, DOWN, buff=0)
        self.play(
            FadeIn(drops, shift=DOWN * 0.5),
            lemon_body.animate.set_color(RED_A), # Slight tint change to lemon ORIGIN
            run_time=2
        )
        self.wait(1.5)
        # 3. The Reveal: Zoom/Highlight (8s - 13s)
        # Move objects to left to make space for explanation
        scene_objects = VGroup(lemon, knife_group, drops)
        self.play(
            scene_objects.animate.scale(0.8).to_edge(LEFT, buff=1),
            run_time=1.5
        )
        # Highlight the orange coating on the knife
        coating_label = Text("Methyl Orange", font_size=24, color=ORANGE).next_to(knife_group, RIGHT)
        arrow = Arrow(start=coating_label.get_left(), end=blade.get_center(), color=ORANGE)
        self.play(
            Indicate(blade_coating, color=ORANGE, scale_factor=1.2),
            Write(coating_label),
            Create(arrow),
            run_time=2.5
        )
        self.wait(1)
        # 4. The Chemistry Equation (13s - 18s)
        reaction_eq.to_edge(RIGHT, buff=0.5).shift(UP * 1)
        self.play(
            Write(reaction_eq),
            run_time=3
        )
        # Add a visual box around the equation
        box = SurroundingRectangle(reaction_eq, color=BLUE, buff=0.2)
        self.play(Create(box), run_time=1)
        self.wait(1)
        # 5. Conclusion/Slogan (18s - 21.2s)
        slogan_group.next_to(box, DOWN, buff=1)
        self.play(
            FadeIn(slogan_group, scale=0.5),
            run_time=2
        )
        # Final pause to fill time
        self.wait(1.236)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 21.236
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
