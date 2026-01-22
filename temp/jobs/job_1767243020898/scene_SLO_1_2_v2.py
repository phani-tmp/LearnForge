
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
                # Scene 1: Introduction to Tastes and Natural Indicators (Turmeric Experiment) - Part 2
                # 1. Setup Objects
                # Bowl for mixing
                bowl = Arc(radius=0.8, start_angle=PI, angle=PI, color=WHITE, stroke_width=4)
                bowl.shift(LEFT * 4 + DOWN * 1)
                # Ingredients
                turmeric_particles = VGroup(*[
                    Dot(radius=0.04, color=YELLOW).move_to(bowl.get_center() + DOWN*0.5 + np.array([np.random.uniform(-0.4, 0.4), np.random.uniform(0, 0.3), 0]))
                    for _ in range(30)
                ])
                # FIX: 'Drop' class does not exist in standard Manim. Replaced with Dot.
                water_drop = Dot(radius=0.15, color=BLUE).next_to(bowl, UP, buff=2)
                # The Paste (Result of mixing)
                turmeric_paste = Ellipse(width=1.2, height=0.4, color=YELLOW, fill_opacity=0.9, fill_color=GOLD)
                turmeric_paste.move_to(bowl.get_bottom() + UP*0.2)
                # The Paper
                paper = Rectangle(height=4, width=3, color=GREY_A, fill_color=WHITE, fill_opacity=1)
                paper.move_to(ORIGIN)
                paper_clip = Rectangle(height=0.2, width=1, color=GREY, fill_opacity=1).next_to(paper, UP, buff=0)
                # The Yellow Paper (After spreading)
                yellow_paper = Rectangle(height=4, width=3, color=GOLD, fill_color=YELLOW, fill_opacity=1)
                yellow_paper.move_to(paper.get_center())
                # Soap Water Beaker
                beaker = VGroup(
                    Line(LEFT*0.5 + UP*0.5, LEFT*0.4 + DOWN*0.5), # Left wall
                    Line(LEFT*0.4 + DOWN*0.5, RIGHT*0.4 + DOWN*0.5), # Bottom
                    Line(RIGHT*0.4 + DOWN*0.5, RIGHT*0.5 + UP*0.5) # Right wall
                ).set_color(WHITE).move_to(RIGHT * 4 + DOWN * 1.5)
                soap_water = Rectangle(width=0.7, height=0.6, color=BLUE_A, fill_color=BLUE_A, fill_opacity=0.5)
                soap_water.move_to(beaker.get_bottom() + UP*0.35)
                # Brush
                brush_handle = Line(UP*1.5, DOWN*0.5, color=ORANGE, stroke_width=6)
                brush_tip = Rectangle(width=0.2, height=0.3, color=BLACK, fill_color=BLACK, fill_opacity=1).next_to(brush_handle, DOWN, buff=0)
                brush = VGroup(brush_handle, brush_tip).move_to(RIGHT * 4 + UP * 1)
                # The Flower Drawing (Chemistry Reaction: Red)
                center = Dot(color=MAROON, radius=0.2).move_to(yellow_paper.get_center())
                petals = VGroup()
                for i in range(6):
                    petal = Ellipse(width=0.6, height=1.5, color=RED_E, fill_color=RED, fill_opacity=0.8)
                    petal.move_to(center.get_center())
                    petal.shift(UP * 0.8)
                    petal.rotate(i * (2 * PI / 6), about_point=center.get_center())
                    petals.add(petal)
                stem = Line(center.get_center(), center.get_center() + DOWN*1.5 + RIGHT*0.2, color=RED_E, stroke_width=4)
                leaf = Ellipse(width=0.4, height=0.8, color=RED_E, fill_color=RED, fill_opacity=0.8).move_to(stem.get_center() + RIGHT*0.3).rotate(-PI/4)
                flower_drawing = VGroup(stem, leaf, petals, center) # Order matters for drawing
                # Labels
                reaction_text = MathTex(r"\text{Turmeric (Yellow)} + \text{Base (Soap)} \rightarrow \text{Red}", font_size=32)
                reaction_text.to_edge(UP)
                # 2. Animation Sequence
                # Step 1: Mixing Ingredients (Approx 4s)
                self.play(Create(bowl), FadeIn(turmeric_particles), run_time=1.5)
                self.play(
                    MoveAlongPath(water_drop, Line(water_drop.get_center(), bowl.get_center())),
                    run_time=1, rate_func=linear
                )
                self.play(FadeOut(water_drop), FadeOut(turmeric_particles), FadeIn(turmeric_paste), run_time=0.5)
                # Stirring motion
                self.play(
                    turmeric_paste.animate.scale(1.1).set_color(YELLOW),
                    Wiggle(bowl, scale_value=1.1, rotation_angle=0.05 * TAU),
                    run_time=1
                )
                # Step 2: Spreading on Paper (Approx 4s)
                self.play(
                    FadeOut(bowl),
                    turmeric_paste.animate.move_to(paper.get_center()),
                    FadeIn(paper),
                    FadeIn(paper_clip),
                    run_time=1.5
                )
                self.play(
                    ReplacementTransform(paper, yellow_paper),
                    FadeOut(turmeric_paste),
                    run_time=2,
                    rate_func=smooth
                )
                # Step 3: Preparing Soap Water (Approx 3s)
                self.play(
                    Create(beaker),
                    FadeIn(soap_water),
                    yellow_paper.animate.shift(LEFT * 1.5),
                    paper_clip.animate.shift(LEFT * 1.5),
                    run_time=1.5
                )
                # Dip brush
                self.play(
                    brush.animate.move_to(beaker.get_top() + UP*0.5),
                    run_time=0.5
                )
                self.play(
                    brush.animate.shift(DOWN * 0.8),
                    run_time=0.5
                )
                self.play(
                    brush.animate.shift(UP * 0.8),
                    brush_tip.animate.set_color(BLUE_A), # Tip gets wet
                    run_time=0.5
                )
                # Step 4: Drawing the Flower (Approx 5s)
                # Move brush to paper
                self.play(brush.animate.move_to(flower_drawing.get_top() + UP*0.5 + LEFT*0.5), run_time=1)
                # Animate drawing with Create, simultaneously revealing the red color
                self.play(
                    Write(reaction_text),
                    Create(flower_drawing),
                    # Simplified path for the brush since get_boundary_path is not a method of VGroup
                    MoveAlongPath(brush, Line(flower_drawing.get_top(), flower_drawing.get_bottom())), 
                    run_time=4,
                    rate_func=linear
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
