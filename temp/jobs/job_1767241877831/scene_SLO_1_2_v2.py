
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
                The provided code contains a section attempting to use Intersection (a Boolean operation) which is then immediately discarded in favor of a manually defined polygon (coated_tip_shape). The Intersection class can sometimes cause rendering issues or require specific backend dependencies (like Skia) that might be failing in the Docker environment, or simply clutter the scene graph if not handled correctly.
        Additionally, the error log indicates a failure to render, and while the Docker error suggests a system issue, removing the potentially problematic and unused geometry calculation is the correct code-level fix to ensure stability.
        Here is the corrected code with the unused Intersection logic removed and the manual shape definition kept.
                # SCENE 1: Acids, Bases & The Magic Lemon Trick - Part 2
                # Narration: "Asalu secret 'Methyl Orange' ane indicator. Magician kathi ki deenni raastaru..."
                # 1. SETUP: PREPARE OBJECTS
                # -----------------------------------------
                # Define Colors
                col_methyl = ORANGE
                col_acid = YELLOW
                col_blood = RED
                col_knife = GREY_B
                # Create Beaker (Container for Methyl Orange)
                beaker_outline = VGroup(
                    Line(LEFT + UP, LEFT + DOWN),
                    Line(LEFT + DOWN, RIGHT + DOWN),
                    Line(RIGHT + DOWN, RIGHT + UP)
                ).set_color(WHITE).scale(0.8).shift(DOWN * 1.5)
                liquid_level = Rectangle(
                    width=1.6, height=1.5
                ).set_fill(col_methyl, opacity=0.8).set_stroke(width=0).move_to(beaker_outline.get_bottom(), aligned_edge=DOWN)
                beaker_group = VGroup(beaker_outline, liquid_level)
                # Create Knife (Handle + Blade)
                handle = Rectangle(width=0.4, height=1.0).set_fill(BLACK, opacity=1).set_stroke(GREY)
                blade = Polygon(
                    [-0.15, 0, 0], [-0.15, -2, 0], [0, -2.2, 0], [0.15, -2, 0], [0.15, 0, 0]
                ).set_fill(col_knife, opacity=0.8).set_stroke(GREY)
                blade.next_to(handle, DOWN, buff=0)
                knife = VGroup(handle, blade).move_to(UP * 2)
                # 2. ANIMATION: DIPPING THE KNIFE (0s - 4s)
                # -----------------------------------------
                self.play(
                    Create(beaker_group),
                    FadeIn(knife, shift=DOWN),
                    run_time=1.5
                )
                # Dip knife
                self.play(
                    knife.animate.move_to(beaker_group.get_center() + UP*0.5),
                    run_time=1,
                    rate_func=linear
                )
                # Coat the tip (Visualizing the secret)
                # Manual shape for the coated tip (more stable than Boolean Intersection)
                coated_tip_shape = Polygon(
                    [-0.15, -1.2, 0], [-0.15, -2, 0], [0, -2.2, 0], [0.15, -2, 0], [0.15, -1.2, 0]
                ).set_fill(col_methyl, opacity=1).set_stroke(width=0).move_to(blade.get_bottom(), aligned_edge=DOWN)
                # Attach coated tip to knife group
                knife.add(coated_tip_shape)
                self.play(FadeIn(coated_tip_shape, run_time=0.5))
                # Lift knife
                self.play(
                    knife.animate.move_to(UP * 2),
                    run_time=1,
                    rate_func=smooth
                )
                # 3. SPLIT SCREEN: LEMON VS KNIFE (4s - 9s)
                # -----------------------------------------
                # Clear beaker, keep knife
                self.play(
                    FadeOut(beaker_group),
                    knife.animate.rotate(PI/2).move_to(RIGHT * 3),
                    run_time=1.5
                )
                # Create Lemon (Left side)
                lemon_body = Ellipse(width=3, height=2.2).set_fill(col_acid, opacity=0.9).set_stroke(YELLOW_E, width=4)
                lemon_pith = Ellipse(width=2.5, height=1.8).set_stroke(WHITE, width=2)
                lemon_label = MathTex(r"\text{Citric Acid}").scale(0.8).move_to(lemon_body.get_center())
                lemon_group = VGroup(lemon_body, lemon_pith, lemon_label).move_to(LEFT * 3)
                # Knife Label
                knife_label = MathTex(r"\text{Methyl Orange}").scale(0.6).next_to(knife, UP)
                self.play(
                    FadeIn(lemon_group, shift=RIGHT),
                    Write(knife_label),
                    run_time=1.5
                )
                # 4. THE REACTION (MAGIC TRICK) (9s - 12s)
                # -----------------------------------------
                # Move knife to lemon
                self.play(
                    VGroup(knife, knife_label).animate.shift(LEFT * 4.5),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Contact point reaction
                contact_point = lemon_body.get_right() + LEFT * 0.5
                reaction_spot = Circle(radius=0.1).set_fill(col_blood, opacity=1).set_stroke(width=0).move_to(contact_point)
                # Expand the red color (simulating blood/reaction)
                self.play(
                    FadeIn(reaction_spot),
                    run_time=0.2
                )
                self.play(
                    reaction_spot.animate.scale(15), # Cover the lemon
                    lemon_label.animate.set_color(WHITE), # Ensure text stays visible
                    run_time=1.5,
                    rate_func=linear
                )
                # 5. THE EXPLANATION TEXT (12s - 15s)
                # -----------------------------------------
                # Clear scene slightly for text focus
                equation = MathTex(
                    r"\text{Methyl Orange}", r" + ", r"\text{Acid}", r" \rightarrow ", r"\text{RED (Blood-like)}"
                ).scale(0.9).to_edge(UP)
                equation[0].set_color(col_methyl)
                equation[2].set_color(col_acid)
                equation[4].set_color(col_blood)
                self.play(
                    FadeOut(knife),
                    FadeOut(knife_label),
                    Transform(lemon_group, VGroup(reaction_spot)), # Collapse visuals into the spot
                    FadeOut(reaction_spot), # Then fade it
                    Write(equation),
                    run_time=2
                )
                # 6. TEXTBOOK REFERENCE (15s - 17.18s)
                # -----------------------------------------
                # Create a stylized book
                book_rect = Rectangle(width=5, height=6, color=WHITE, fill_color=WHITE, fill_opacity=0.1)
                book_spine = Line(book_rect.get_corner(DL), book_rect.get_corner(UL), color=GREY, stroke_width=5)
                book_title = Text("7th Class Science", font_size=24).next_to(book_rect.get_top(), DOWN)
                text_lines = VGroup(*[
                    Line(LEFT*2, RIGHT*2, color=GREY_B).shift(DOWN * i * 0.4) for i in range(8)
                ]).move_to(book_rect.get_center())
                # Highlight "Acids and Bases"
                topic_text = MathTex(r"\textbf{Acids \& Bases}").set_color(BLUE).move_to(text_lines[0].get_center())
                text_lines[0].set_opacity(0) # Hide the line where text goes
                book_group = VGroup(book_rect, book_spine, book_title, text_lines, topic_text).move_to(DOWN * 0.5)
                self.play(
                    FadeOut(equation),
                    FadeIn(book_group, shift=UP),
                    run_time=2
                )
                self.wait(0.18)
        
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
