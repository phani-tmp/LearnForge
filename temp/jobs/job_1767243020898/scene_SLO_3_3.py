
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
                # Scene 3: Acids and Bases in Daily Life: Natural Sources and Mineral Acids - Part 3
        # Duration: ~14.324 seconds
        # 1. SETUP TITLES
        title = Text("Mineral Acids", font_size=42, color=TEAL).to_edge(UP)
        subtitle = Text("(Prepared from Minerals)", font_size=28, color=GREY).next_to(title, DOWN)
        # 2. CREATE VISUAL ASSETS
        # --- Minerals (Rocks) ---
        # Creating jagged polygons to represent raw minerals
        rock1 = Polygon(
            [-0.8, -0.5, 0], [-1.2, 0.2, 0], [-0.5, 0.8, 0], [0.2, 0.1, 0], [0.0, -0.6, 0],
            color=GREY_B, fill_opacity=1, fill_color=GREY_C
        ).scale(0.8)
        rock2 = Polygon(
            [0, 0, 0], [0.5, 0.6, 0], [1.1, 0.2, 0], [0.8, -0.4, 0],
            color=GREY_D, fill_opacity=1, fill_color=GREY_E
        ).scale(0.7).move_to(rock1.get_right() + DOWN * 0.2)
        rock3 = Polygon(
            [-0.5, 0, 0], [0, 0.5, 0], [0.4, 0, 0], [0, -0.4, 0],
            color=GREY_A, fill_opacity=1, fill_color=GREY_B
        ).scale(0.5).move_to(rock1.get_center() + RIGHT * 0.3 + UP * 0.2)
        minerals_group = VGroup(rock1, rock2, rock3).move_to(LEFT * 4.5)
        minerals_label = Text("Minerals", font_size=24, color=WHITE).next_to(minerals_group, DOWN)
        # --- Processing Arrow ---
        process_arrow = Arrow(start=LEFT * 2.5, end=LEFT * 0.5, color=WHITE, buff=0.1)
        process_text = Text("Processing", font_size=18, color=YELLOW).next_to(process_arrow, UP, buff=0.1)
        # --- Bottles Construction Helper ---
        # We create bottles manually to avoid class definitions
        bottles_group = VGroup()
        liquids_group = VGroup()
        labels_group = VGroup()
        names_group = VGroup()
        # Data for bottles: (Formula, Name, Color, Position_Offset)
        acids_data = [
            (r"HCl", "Hydrochloric Acid", BLUE, 0),
            (r"H_2SO_4", "Sulphuric Acid", YELLOW, 2.5),
            (r"HNO_3", "Nitric Acid", RED, 5)
        ]
        base_x = 0.5 # Starting X position for first bottle
        for formula, name, color, x_offset in acids_data:
            # Bottle shape
            body = RoundedRectangle(height=1.8, width=1.2, corner_radius=0.2, color=WHITE, stroke_width=2)
            neck = Rectangle(height=0.5, width=0.5, color=WHITE, stroke_width=2).next_to(body, UP, buff=0)
            rim = RoundedRectangle(height=0.15, width=0.7, corner_radius=0.05, color=WHITE, stroke_width=2).next_to(neck, UP, buff=0)
            # Liquid inside
            liquid = Rectangle(height=1.2, width=1.1, color=color, fill_opacity=0.6, stroke_width=0)
            liquid.move_to(body.get_bottom()).shift(UP * 0.65)
            # Label on bottle
            chem_label = MathTex(formula, font_size=32, color=WHITE).move_to(body.get_center())
            # Name below bottle
            name_text = Text(name, font_size=20, color=color).next_to(body, DOWN, buff=0.3)
            # Grouping
            bottle_structure = VGroup(body, neck, rim)
            full_bottle = VGroup(bottle_structure, liquid, chem_label, name_text)
            full_bottle.move_to(RIGHT * (base_x + x_offset) + DOWN * 0.5)
            bottles_group.add(bottle_structure)
            liquids_group.add(liquid)
            labels_group.add(chem_label)
            names_group.add(name_text)
        # 3. ANIMATION SEQUENCE
        # Time: 0s - 2s: Title and Minerals
        self.play(
            Write(title),
            FadeIn(subtitle),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            FadeIn(minerals_group, shift=UP),
            Write(minerals_label),
            run_time=1.5
        )
        # Time: 3.5s - 5.5s: Processing Animation
        self.play(
            GrowArrow(process_arrow),
            FadeIn(process_text),
            run_time=1
        )
        # Create empty bottles first
        self.play(
            Create(bottles_group),
            run_time=1.5,
            rate_func=linear
        )
        # Time: 5.5s - 9s: Transform Minerals to Acid (Abstract representation)
        # We create small particles from minerals that flow into bottles
        particles = VGroup(*[Dot(color=GREY, radius=0.05) for _ in range(15)])
        particles.move_to(minerals_group.get_center())
        self.play(
            MoveAlongPath(particles, Line(minerals_group.get_center(), process_arrow.get_end())),
            run_time=1,
            rate_func=linear
        )
        # Transform particles into liquids filling the bottles
        self.play(
            ReplacementTransform(particles, liquids_group),
            run_time=2,
            rate_func=smooth
        )
        # Time: 9s - 12s: Labeling
        self.play(
            Write(labels_group),
            run_time=1.5
        )
        self.play(
            FadeIn(names_group, shift=UP),
            run_time=1.5
        )
        # Time: 12s - 14.324s: Final hold and highlight
        box = SurroundingRectangle(VGroup(bottles_group, names_group), color=TEAL, buff=0.2)
        self.play(
            Create(box),
            run_time=1.5
        )
        self.wait(0.824) # Adjust to hit total duration
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.324
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
