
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
                The error in the log (Cannot connect to the Docker daemon) indicates a system-level issue with the Docker service, but looking at the Python code, there is a distinct **TypeError** waiting to happen.
        The line bac.get_center() + Vector([0.4, -0.4, 0]) attempts to add a numpy array (coordinate) to a Manim Vector Mobject (an arrow graphic). This is invalid arithmetic. To calculate a position offset, you must use a numpy array or Manim's direction constants.
        Here is the corrected code with the vector arithmetic fixed.
                # 1. Setup Scene Elements
                # Title
                title = Text("Chemistry in Daily Life: Toothpaste", font_size=36, color=BLUE).to_edge(UP)
                self.play(Write(title), run_time=1)
                # Draw a stylized Tooth (Molar)
                # Using a rounded rectangle and two circles for roots/crown abstractly
                body = RoundedRectangle(corner_radius=0.4, height=2.5, width=2.2, color=GREY_A, fill_color=WHITE, fill_opacity=1)
                root1 = Ellipse(width=0.8, height=1.5, color=GREY_A, fill_color=WHITE, fill_opacity=1).move_to(body.get_bottom() + LEFT*0.5)
                root2 = Ellipse(width=0.8, height=1.5, color=GREY_A, fill_color=WHITE, fill_opacity=1).move_to(body.get_bottom() + RIGHT*0.5)
                # Group and unite to make it look seamless
                # Note: Adding objects to 'tooth' removes them from 'tooth_shape', so we just define 'tooth'
                tooth = VGroup(root1, root2, body) 
                tooth.move_to(DOWN * 0.5)
                # Initial state: Slightly yellow (dirty)
                body.set_fill(color="#FFFDD0") # Cream color
                root1.set_fill(color="#FFFDD0")
                root2.set_fill(color="#FFFDD0")
                self.play(FadeIn(tooth), run_time=1.5)
                # 2. Bacteria and Acid Attack
                # Bacteria: Small green blobs
                bacteria_pos = [
                    tooth.get_top() + DOWN*0.4 + LEFT*0.5,
                    tooth.get_top() + DOWN*0.6 + RIGHT*0.4,
                    tooth.get_center() + UP*0.2
                ]
                bacteria = VGroup(*[
                    Circle(radius=0.15, color=GREEN, fill_opacity=0.8, stroke_width=1).move_to(pos)
                    for pos in bacteria_pos
                ])
                # Acid Ions (H+)
                acids = VGroup()
                for bac in bacteria:
                    h_ion = MathTex("H^+", color=RED, font_size=24).move_to(bac.get_center())
                    acids.add(h_ion)
                # Animate Bacteria appearing
                self.play(ScaleInPlace(bacteria, 1.2), run_time=1)
                # Animate Acid production (moving out from bacteria)
                # FIX: Replaced Vector() (which creates an Arrow Mobject) with np.array/direction constants for coordinate math
                acid_targets = [
                    bac.get_center() + RIGHT * 0.4 + DOWN * 0.4 for bac in bacteria
                ]
                acid_anims = []
                for i, acid in enumerate(acids):
                    acid_anims.append(acid.animate.move_to(acid_targets[i]))
                self.play(
                    AnimationGroup(*acid_anims, lag_ratio=0.1),
                    tooth.animate.set_color(YELLOW_E), # Tooth decaying visual
                    run_time=2
                )
                label_acid = MathTex(r"\text{Acids } (H^+)", color=RED, font_size=30).next_to(tooth, LEFT)
                self.play(Write(label_acid), run_time=1)
                # 3. Introduction of Base (Toothpaste)
                # Represented by Blue Bubbles with OH-
                foam_positions = [
                    tooth.get_top() + UP*0.5,
                    tooth.get_top() + UP*0.5 + LEFT*0.8,
                    tooth.get_top() + UP*0.5 + RIGHT*0.8,
                ]
                bases = VGroup()
                for pos in foam_positions:
                    bubble = Circle(radius=0.3, color=BLUE_A, fill_color=BLUE, fill_opacity=0.5)
                    text = MathTex("OH^-", color=WHITE, font_size=20)
                    base_particle = VGroup(bubble, text).move_to(pos)
                    bases.add(base_particle)
                label_base = MathTex(r"\text{Base } (OH^-)", color=BLUE, font_size=30).next_to(tooth, RIGHT)
                self.play(
                    FadeIn(bases, shift=DOWN),
                    Write(label_base),
                    run_time=1.5
                )
                # 4. Neutralization Reaction
                # Move Bases to Acids
                neutralization_text = MathTex(r"H^+ + OH^- \rightarrow H_2O", font_size=36, color=GOLD)
                neutralization_text.to_edge(DOWN)
                self.play(Write(neutralization_text), run_time=1)
                # Animate mixing
                reaction_anims = []
                for i in range(len(acids)):
                    # Move base to acid
                    reaction_anims.append(bases[i].animate.move_to(acids[i].get_center()))
                self.play(AnimationGroup(*reaction_anims), run_time=1.5)
                # Flash to show reaction and remove ions/bacteria
                self.play(
                    FadeOut(acids),
                    FadeOut(bases),
                    FadeOut(bacteria),
                    FadeOut(label_acid),
                    FadeOut(label_base),
                    tooth.animate.set_color(WHITE), # Clean tooth
                    body.animate.set_fill(WHITE),
                    root1.animate.set_fill(WHITE),
                    root2.animate.set_fill(WHITE),
                    run_time=1.5
                )
                # 5. Final Protection (Shield & Smile)
                # Create a simple shield shape
                shield = VGroup(
                    RegularPolygon(n=3, start_angle=PI, color=BLUE).scale(0.5),
                    MathTex(r"\text{pH}", color=WHITE, font_size=24)
                ).move_to(tooth.get_corner(UR))
                # Create a smile on the tooth
                smile = Arc(radius=0.6, start_angle=PI*1.2, angle=PI*0.6, color=BLACK, stroke_width=4)
                smile.move_to(body.get_center() + DOWN*0.2)
                eyes = VGroup(
                    Dot(color=BLACK).move_to(body.get_center() + UP*0.3 + LEFT*0.3),
                    Dot(color=BLACK).move_to(body.get_center() + UP*0.3 + RIGHT*0.3)
                )
                final_label = Text("Prevents Decay", font_size=28, color=GREEN).next_to(tooth, DOWN)
                self.play(
                    Create(smile),
                    Create(eyes),
                    FadeIn(shield, scale=0.5),
                    Transform(neutralization_text, final_label),
                    run_time=2
                )
                # Hold for narration to finish
                self.wait(2.5)
        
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
