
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
                # --- SETUP ---
                # Duration plan: ~14 seconds total
                # 0-4s: Ant biting animation
                # 4-9s: Acid injection and Chemical Formula
                # 9-14s: Natural Acids definition with icons
                # --- ASSETS CREATION ---
                # 1. The Skin (Abstract representation)
                skin_surface = Rectangle(
                    width=16, height=4, 
                    fill_color=MAROON_A, fill_opacity=0.4, stroke_width=0
                ).to_edge(DOWN, buff=0)
                skin_cells = VGroup(*[
                    Circle(radius=0.5, color=MAROON_B, fill_opacity=0.2)
                    for _ in range(15)
                ]).arrange(RIGHT, buff=-0.2).move_to(skin_surface.get_top() + DOWN*0.5)
                skin_group = VGroup(skin_surface, skin_cells)
                # 2. The Ant (Geometric Abstraction)
                # Body parts
                abdomen = Ellipse(width=1.2, height=0.9, color=RED_E, fill_opacity=1)
                thorax = Circle(radius=0.35, color=RED, fill_opacity=1)
                head = Circle(radius=0.3, color=RED, fill_opacity=1)
                # Assemble body
                body_parts = VGroup(abdomen, thorax, head).arrange(LEFT, buff=-0.1)
                # Legs (Lines)
                leg_l1 = Line(thorax.get_center(), thorax.get_center() + DL * 0.8 + LEFT * 0.2, color=RED_E)
                leg_l2 = Line(thorax.get_center(), thorax.get_center() + DOWN * 0.8, color=RED_E)
                leg_l3 = Line(thorax.get_center(), thorax.get_center() + DR * 0.8 + RIGHT * 0.2, color=RED_E)
                legs = VGroup(leg_l1, leg_l2, leg_l3)
                # Mirror legs for the other side (visual trick, just behind)
                legs_back = legs.copy().set_stroke(opacity=0.5).shift(UP*0.2)
                # Mandibles (The biting part)
                mandible_top = Triangle(color=DARK_GRAY, fill_opacity=1).scale(0.15).rotate(-90*DEGREES).next_to(head, LEFT, buff=-0.05).shift(UP*0.1)
                mandible_bottom = Triangle(color=DARK_GRAY, fill_opacity=1).scale(0.15).rotate(-90*DEGREES).next_to(head, LEFT, buff=-0.05).shift(DOWN*0.1)
                mandibles = VGroup(mandible_top, mandible_bottom)
                ant = VGroup(legs_back, body_parts, legs, mandibles).scale(1.5)
                ant.move_to(UP * 2 + RIGHT * 3) # Start position
                # 3. Acid Droplet & Formula
                # REPLACEMENT: Construct a drop shape manually using VGroup of Triangle and Circle
                acid_droplet = VGroup(
                    Triangle(fill_opacity=1).scale(0.5).rotate(180*DEGREES).shift(DOWN*0.2),
                    Circle(fill_opacity=1).scale(0.35)
                ).set_color(YELLOW).set_opacity(0.8).scale(0.2)
                acid_droplet.rotate(180*DEGREES) # Pointy end up/rounded down acting as liquid
                formic_label = Text("Formic Acid", font_size=36, color=YELLOW).to_edge(UP).shift(LEFT*2)
                formic_formula = MathTex(r"HCOOH", color=YELLOW).next_to(formic_label, DOWN)
                # Structural formula for detail
                struct_formula = MathTex(
                    r"H - \overset{O}{\overset{||}{C}} - O - H"
                ).scale(0.8).next_to(formic_label, DOWN)
                # 4. Natural Acids Icons (Plant and Animal abstraction)
                # Leaf
                leaf_body = Intersection(
                    Circle(radius=1).shift(LEFT*0.6), 
                    Circle(radius=1).shift(RIGHT*0.6), 
                    color=GREEN, fill_opacity=0.5
                )
                leaf_stem = Line(leaf_body.get_bottom(), leaf_body.get_bottom() + DOWN*0.5, color=GREEN)
                plant_icon = VGroup(leaf_body, leaf_stem).scale(0.8)
                # Animal (Paw print abstraction)
                pad_main = Circle(radius=0.4, color=GREY_B, fill_opacity=1)
                pad_1 = Circle(radius=0.15, color=GREY_B, fill_opacity=1).next_to(pad_main, UL, buff=0.05)
                pad_2 = Circle(radius=0.15, color=GREY_B, fill_opacity=1).next_to(pad_main, UP, buff=0.1)
                pad_3 = Circle(radius=0.15, color=GREY_B, fill_opacity=1).next_to(pad_main, UR, buff=0.05)
                animal_icon = VGroup(pad_main, pad_1, pad_2, pad_3).scale(0.8)
                natural_group = VGroup(plant_icon, animal_icon).arrange(RIGHT, buff=2)
                natural_label = Text("Natural Acids", font_size=42, color=GREEN).next_to(natural_group, UP)
                final_group = VGroup(natural_label, natural_group).move_to(ORIGIN)
                # --- ANIMATION SEQUENCE ---
                # Scene 1: Ant Bite (0s - 4s)
                self.play(
                    FadeIn(skin_group, shift=UP),
                    FadeIn(ant, shift=LEFT),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Ant moves to bite
                self.play(
                    ant.animate.move_to(skin_surface.get_top() + UP * 0.8 + LEFT * 1).rotate(15*DEGREES),
                    run_time=1.5,
                    rate_func=linear
                )
                # Bite action (Mandibles pinch)
                self.play(
                    mandible_top.animate.shift(DOWN*0.05),
                    mandible_bottom.animate.shift(UP*0.05),
                    run_time=0.5,
                    rate_func=linear
                )
                # Scene 2: Acid Injection (4s - 8s)
                # Position droplet at mandibles
                acid_droplet.move_to(mandibles.get_center())
                self.play(
                    FadeIn(acid_droplet),
                    run_time=0.5
                )
                # Droplet enters skin
                self.play(
                    acid_droplet.animate.move_to(skin_cells.get_center() + LEFT*1).set_opacity(0),
                    Flash(skin_cells.get_center() + LEFT*1, color=RED, line_length=0.2, flash_radius=0.5),
                    skin_cells.animate.set_color(RED), # Inflammation
                    run_time=1.5,
                    rate_func=linear
                )
                # Label and Formula appear
                self.play(
                    Write(formic_label),
                    run_time=1
                )
                self.play(
                    Write(struct_formula),
                    run_time=1
                )
                self.wait(0.5)
                # Scene 3: Generalization to Natural Acids (8s - 13.89s)
                # Clean up ant scene
                self.play(
                    FadeOut(ant),
                    FadeOut(skin_group),
                    FadeOut(acid_droplet), # Ensure it's gone
                    ReplacementTransform(VGroup(formic_label, struct_formula), natural_label),
                    run_time=1.5
                )
                # Show icons
                self.play(
                    FadeIn(plant_icon, shift=UP),
                    FadeIn(animal_icon, shift=UP),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Subtitles for the icons
                plant_text = Text("Plants (e.g. Nettle)", font_size=24, color=WHITE).next_to(plant_icon, DOWN)
                animal_text = Text("Animals (e.g. Ants)", font_size=24, color=WHITE).next_to(animal_icon, DOWN)
                self.play(
                    Write(plant_text),
                    Write(animal_text),
                    run_time=1.5
                )
                self.wait(1)
        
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
