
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
        # ASSETS GENERATION (Vector Graphics)
        # ---------------------------------------------------------
        # 1. LEMON
        lemon_body = Ellipse(width=2.5, height=2.0, color=YELLOW, fill_opacity=0.9)
        lemon_tip_l = Arc(radius=0.3, start_angle=PI/2, angle=PI, color=YELLOW, fill_opacity=0.9).move_to(lemon_body.get_left())
        lemon_tip_r = Arc(radius=0.3, start_angle=-PI/2, angle=PI, color=YELLOW, fill_opacity=0.9).move_to(lemon_body.get_right())
        lemon_pores = VGroup(*[
            Dot(point=lemon_body.get_center() + np.array([np.random.uniform(-1, 1), np.random.uniform(-0.8, 0.8), 0]), 
                radius=0.02, color=GOLD, fill_opacity=0.6)
            for _ in range(15)
        ])
        lemon = VGroup(lemon_body, lemon_tip_l, lemon_tip_r, lemon_pores)
        lemon_label = MathTex(r"\text{Lemon}").scale(0.6).next_to(lemon, DOWN)
        lemon_group = VGroup(lemon, lemon_label)
        # 2. TAMARIND (Stylized as curved brown segments)
        tamarind_color = MAROON_E # Approximation for brown
        tam1 = Ellipse(width=1, height=0.6, color=tamarind_color, fill_opacity=1).rotate(30*DEGREES)
        tam2 = Ellipse(width=1, height=0.7, color=tamarind_color, fill_opacity=1).next_to(tam1, DR, buff=-0.3).rotate(10*DEGREES)
        tam3 = Ellipse(width=1, height=0.6, color=tamarind_color, fill_opacity=1).next_to(tam2, DR, buff=-0.3).rotate(-10*DEGREES)
        tamarind = VGroup(tam1, tam2, tam3).move_to(ORIGIN)
        tamarind_label = MathTex(r"\text{Tamarind}").scale(0.6).next_to(tamarind, DOWN)
        tamarind_group = VGroup(tamarind, tamarind_label)
        # 3. CURD (Bowl with white substance)
        bowl = Arc(radius=0.8, start_angle=PI, angle=PI, color=BLUE_E, fill_opacity=0.5)
        bowl_line = Line(bowl.get_left(), bowl.get_right(), color=BLUE_E)
        curd_substance = SemiCircle(radius=0.75, color=WHITE, fill_opacity=0.9).move_to(bowl.get_center() + DOWN*0.05)
        curd = VGroup(curd_substance, bowl, bowl_line)
        curd_label = MathTex(r"\text{Curd}").scale(0.6).next_to(curd, DOWN)
        curd_group = VGroup(curd, curd_label)
        # POSITIONING
        lemon_group.move_to(3 * LEFT)
        tamarind_group.move_to(ORIGIN)
        curd_group.move_to(3 * RIGHT)
        # ---------------------------------------------------------
        # ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # SCENE START: Appear foods (0s - 4s)
        self.play(
            FadeIn(lemon_group, shift=UP),
            FadeIn(tamarind_group, shift=UP),
            FadeIn(curd_group, shift=UP),
            run_time=2,
            rate_func=smooth
        )
        self.wait(1)
        # EQUATION OVERLAY (4s - 8s)
        # Note: Using English primarily. Telugu added as Text, dependent on system fonts.
        # If Telugu font missing, it might render boxes, but logic holds.
        equation = MathTex(r"\text{SOUR} = \text{ACID}").scale(1.5).to_edge(UP)
        telugu_sub = Text("(ఆమ్లాలు)", font_size=36, color=YELLOW).next_to(equation, DOWN)
        self.play(Write(equation), FadeIn(telugu_sub), run_time=1.5)
        # Highlight the "Acid" connection
        box = SurroundingRectangle(equation, color=RED, buff=0.2)
        self.play(Create(box), run_time=1)
        self.wait(1)
        # ZOOM INTO LEMON & CHEMISTRY (8s - 13s)
        # Fade out others, ORIGIN lemon, zoom in
        self.play(
            FadeOut(tamarind_group),
            FadeOut(curd_group),
            FadeOut(equation),
            FadeOut(telugu_sub),
            FadeOut(box),
            lemon_group.animate.move_to(ORIGIN).scale(3),
            run_time=1.5
        )
        # Create simplified Citric Acid molecules (C-C-C backbone style)
        def create_molecule():
            c1 = Circle(radius=0.15, color=GREY, fill_opacity=1)
            c2 = Circle(radius=0.15, color=GREY, fill_opacity=1).next_to(c1, RIGHT, buff=0.1)
            c3 = Circle(radius=0.15, color=GREY, fill_opacity=1).next_to(c2, RIGHT, buff=0.1)
            oxygens = VGroup()
            # Add some red oxygen atoms
            o1 = Circle(radius=0.12, color=RED, fill_opacity=1).next_to(c1, UP, buff=0.05)
            o2 = Circle(radius=0.12, color=RED, fill_opacity=1).next_to(c2, DOWN, buff=0.05)
            o3 = Circle(radius=0.12, color=RED, fill_opacity=1).next_to(c3, UP, buff=0.05)
            bonds = VGroup(
                Line(c1.get_center(), c2.get_center()),
                Line(c2.get_center(), c3.get_center()),
                Line(c1.get_center(), o1.get_center()),
                Line(c2.get_center(), o2.get_center()),
                Line(c3.get_center(), o3.get_center())
            ).set_stroke(width=2, color=WHITE)
            return VGroup(bonds, c1, c2, c3, o1, o2, o3)
        molecules = VGroup()
        for _ in range(5):
            mol = create_molecule()
            # Random position within the lemon ellipse roughly
            pos = np.array([np.random.uniform(-2, 2), np.random.uniform(-1, 1), 0])
            mol.move_to(pos)
            mol.rotate(np.random.uniform(0, 2*PI))
            molecules.add(mol)
        chem_label = MathTex(r"\text{Citric Acid Molecules}").scale(0.8).to_edge(UP)
        self.play(
            FadeIn(molecules), 
            Write(chem_label),
            lemon.animate.set_opacity(0.3), # Dim the lemon to see molecules
            run_time=1.5
        )
        # Float animation
        self.play(
            molecules.animate.shift(UP*0.2),
            rate_func=linear,
            run_time=1.0,
            yoyo=True, 
            repeat=True
        ) # This runs for a bit, but we need to interrupt or just run for fixed time manually
        # Since yoyo/repeat is tricky in sequential flow without updaters, let's just do a simple transform
        # NOTE: To strictly fit the timeline, we stop the loop logic and just do a shift
        self.play(molecules.animate.shift(DOWN*0.4), run_time=1, rate_func=smooth)
        # NOTEBOOK WRITING (13s - 17.3s)
        # Clear scene
        self.play(
            FadeOut(lemon_group),
            FadeOut(molecules),
            FadeOut(chem_label),
            run_time=0.5
        )
        # Notebook page
        page = Rectangle(width=6, height=4, color=WHITE, fill_color=WHITE, fill_opacity=1)
        lines = VGroup(*[
            Line(start=page.get_left() + np.array([0.5, y, 0]), 
                 end=page.get_right() + np.array([-0.5, y, 0]), 
                 color=BLUE_A, stroke_width=2)
            for y in np.arange(1.5, -1.8, -0.5)
        ])
        notebook = VGroup(page, lines)
        note_text = MathTex(r"\text{Acids are sour}").set_color(BLACK).move_to(lines[1].get_center() + UP*0.1)
        self.play(FadeIn(notebook), run_time=0.8)
        self.play(Write(note_text), run_time=2.5, rate_func=linear)
        self.wait(0.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 17.3
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
