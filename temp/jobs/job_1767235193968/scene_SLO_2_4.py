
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
        # SCENE SETUP
        # ---------------------------------------------------------
        # 1. MIXING PHASE (Approx 0-8 seconds)
        # ------------------------------------
        # Create a bowl (Semi-circle)
        bowl = Arc(radius=1.2, start_angle=PI, angle=PI, color=WHITE, stroke_width=4)
        bowl.set_fill(color=GREY_A, opacity=0.2)
        bowl.shift(DOWN * 1)
        # Create Turmeric Powder (Random dots acting as powder)
        powder_particles = VGroup(*[
            Dot(radius=0.06, color=GOLD).move_to(
                bowl.get_bottom() + UP * 0.3 + np.array([
                    np.random.uniform(-0.6, 0.6), 
                    np.random.uniform(0, 0.4), 
                    0
                ])
            ) for _ in range(50)
        ])
        # Label for ingredients
        ingredients_label = MathTex(r"\text{Turmeric Powder} + \text{Water}").scale(0.8)
        ingredients_label.to_edge(UP)
        self.play(Create(bowl), FadeIn(powder_particles), Write(ingredients_label), run_time=2)
        # Add Water (Blue drops falling)
        drops = VGroup(*[
            Circle(radius=0.1, color=BLUE, fill_opacity=0.8).move_to(UP * 2 + RIGHT * np.random.uniform(-0.2, 0.2))
            for _ in range(3)
        ])
        # Animate drops falling and merging
        for drop in drops:
            self.play(
                drop.animate(rate_func=linear).move_to(bowl.get_center() + DOWN*0.5), 
                run_time=0.4
            )
            self.remove(drop) # Remove drop as it "mixes"
        # Stirring Action (A line moving back and forth)
        spoon = Line(UP * 1.5, bowl.get_center(), color=GREY, stroke_width=6)
        self.play(FadeIn(spoon), run_time=0.5)
        # Stirring animation: Spoon wiggles, particles swirl
        for _ in range(3):
            self.play(
                Rotate(spoon, angle=0.3, about_point=UP*1.5, rate_func=smooth),
                Rotate(powder_particles, angle=0.5, about_point=bowl.get_bottom(), rate_func=smooth),
                run_time=0.4
            )
            self.play(
                Rotate(spoon, angle=-0.6, about_point=UP*1.5, rate_func=smooth),
                Rotate(powder_particles, angle=-0.5, about_point=bowl.get_bottom(), rate_func=smooth),
                run_time=0.4
            )
            self.play(Rotate(spoon, angle=0.3, about_point=UP*1.5, rate_func=smooth), run_time=0.2)
        # Transform powder + water into a solid paste (Filled Sector)
        paste_blob = Sector(outer_radius=1.1, angle=PI, start_angle=PI, color=YELLOW, fill_opacity=0.9)
        paste_blob.move_to(bowl.get_center())
        self.play(
            FadeOut(spoon),
            ReplacementTransform(powder_particles, paste_blob),
            ingredients_label.animate.become(MathTex(r"\text{Turmeric Paste}").move_to(UP*3)),
            run_time=1.5
        )
        self.wait(1)
        # ---------------------------------------------------------
        # 2. APPLICATION PHASE (Approx 8-18 seconds)
        # ---------------------------------------------------------
        # Move bowl aside and bring in paper
        mixing_group = VGroup(bowl, paste_blob)
        paper = Rectangle(height=4, width=3, color=GREY, fill_color=WHITE, fill_opacity=1)
        paper.move_to(ORIGIN)
        self.play(
            mixing_group.animate.scale(0.5).to_corner(UL),
            FadeIn(paper, shift=UP),
            run_time=2
        )
        # Simulation of applying paste: A yellow rectangle growing over the white one
        # Create a "brush" (small circle)
        brush = Circle(radius=0.3, color=YELLOW, fill_opacity=1)
        brush.move_to(mixing_group.get_center())
        # Move brush to paper
        self.play(brush.animate.move_to(paper.get_corner(UL)), run_time=1)
        # The yellow layer (initially width 0)
        yellow_layer = Rectangle(height=4, width=0.01, color=YELLOW, fill_opacity=0.8, stroke_width=0)
        yellow_layer.align_to(paper, UL)
        # Animate brush moving zigzag down the paper, revealing the yellow layer
        # We simplify this by stretching the yellow layer as the brush moves
        path = VMobject()
        path.set_points_as_corners([
            paper.get_corner(UL), paper.get_corner(UR),
            paper.get_right() + UP*1, paper.get_left() + UP*1,
            paper.get_left(), paper.get_right(),
            paper.get_right() + DOWN*1, paper.get_left() + DOWN*1,
            paper.get_corner(DL), paper.get_corner(DR)
        ])
        self.add(yellow_layer)
        # Synchronize brush movement with filling the paper
        self.play(
            MoveAlongPath(brush, path, rate_func=linear),
            yellow_layer.animate(rate_func=linear).stretch_to_fit_width(3).align_to(paper, LEFT),
            run_time=5
        )
        self.play(FadeOut(brush), FadeOut(mixing_group), run_time=1)
        # ---------------------------------------------------------
        # 3. DRYING PHASE (Approx 18-28 seconds)
        # ---------------------------------------------------------
        # Create Sun for drying
        sun_body = Circle(radius=0.6, color=YELLOW, fill_opacity=1).to_corner(UR)
        rays = VGroup(*[
            Line(start=sun_body.get_center(), end=sun_body.get_center() + 1.2 * (RIGHT * np.cos(theta) + UP * np.sin(theta)), color=YELLOW)
            for theta in np.linspace(0, 2*PI, 12)
        ])
        sun = VGroup(sun_body, rays)
        drying_text = MathTex(r"\text{Drying...}").next_to(sun, DOWN)
        self.play(FadeIn(sun), Write(drying_text), run_time=1.5)
        # Evaporation lines (Wavy lines moving up from paper)
        waves = VGroup(*[
            FunctionGraph(lambda x: 0.1 * np.sin(3 * x), x_range=[-0.5, 0.5], color=GREY).move_to(paper.get_center() + UP * i + RIGHT * j)
            for i in range(-1, 2) for j in [-0.5, 0.5]
        ])
        # Animate paper turning a deeper, solid yellow (drying effect)
        final_paper_color = Rectangle(height=4, width=3, color=GOLD, fill_opacity=1).move_to(paper.get_center())
        self.play(
            waves.animate(rate_func=linear).shift(UP * 1).set_opacity(0),
            Transform(yellow_layer, final_paper_color),
            Rotate(rays, angle=PI/2, rate_func=linear),
            run_time=3
        )
        # 4. FINAL RESULT
        # Label: Pasupu Kaagitam
        final_label = MathTex(r"\text{Turmeric Paper (Pasupu Kaagitam)}", color=GOLD)
        final_label.next_to(paper, DOWN)
        self.play(
            Write(final_label),
            FadeOut(waves),
            FadeOut(sun),
            FadeOut(drying_text),
            ingredients_label.animate.set_opacity(0),
            run_time=2
        )
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 28.364
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
