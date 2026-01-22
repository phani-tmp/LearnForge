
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
                The code logic is mostly correct, but the bubbles VGroup is created and populated but **never added to the scene**. This means the fizz animation would run on invisible objects. Additionally, the Docker error in the log is an infrastructure issue (Docker daemon not running), which cannot be fixed by changing the Python code, but the code fix ensures that when the renderer works, the scene renders correctly.
        Here is the corrected inner code with self.add(bubbles) included to ensure the bubbles are visible during the reaction.
                # Scene 8: Introduction to Salts: Formation, Types, and Classification - Part 1
                # 1. Setup Objects
                # Beaker
                beaker_width = 3
                beaker_height = 4
                beaker_bottom = Line(start=LEFT * beaker_width / 2, end=RIGHT * beaker_width / 2).set_stroke(WHITE, 4)
                beaker_left = Line(start=LEFT * beaker_width / 2, end=LEFT * beaker_width / 2 + UP * beaker_height).set_stroke(WHITE, 4)
                beaker_right = Line(start=RIGHT * beaker_width / 2, end=RIGHT * beaker_width / 2 + UP * beaker_height).set_stroke(WHITE, 4)
                beaker = VGroup(beaker_bottom, beaker_left, beaker_right).move_to(DOWN * 1)
                # Bottles
                def create_bottle(color, label_tex, position):
                    body = Rectangle(height=2.5, width=1.5, fill_color=color, fill_opacity=0.6, stroke_color=WHITE)
                    neck = Rectangle(height=0.8, width=0.5, fill_color=color, fill_opacity=0.6, stroke_color=WHITE)
                    neck.next_to(body, UP, buff=0)
                    label = Tex(label_tex, color=WHITE).scale(0.8).move_to(body.get_center())
                    bottle = VGroup(body, neck, label).move_to(position)
                    return bottle
                acid_bottle = create_bottle(RED, "ACID", UP * 1.5 + LEFT * 4)
                base_bottle = create_bottle(BLUE, "BASE", UP * 1.5 + RIGHT * 4)
                # Liquids (Initial state inside beaker - invisible initially)
                liquid_in_beaker = Rectangle(
                    width=beaker_width - 0.2, 
                    height=0.1, 
                    fill_color=PURPLE, 
                    fill_opacity=0.8, 
                    stroke_width=0
                ).move_to(beaker_bottom.get_center() + UP * 0.05)
                # Streams
                stream_left = Line(
                    start=acid_bottle.get_top() + LEFT*0.25, 
                    end=beaker.get_bottom(),
                    stroke_width=6,
                    color=RED
                ).set_opacity(0)
                stream_right = Line(
                    start=base_bottle.get_top() + RIGHT*0.25,
                    end=beaker.get_bottom(),
                    stroke_width=6,
                    color=BLUE
                ).set_opacity(0)
                # Text Labels
                title_text = Tex(r"Neutralization / Tatasthikaranam", color=YELLOW).to_edge(UP)
                equation = MathTex(
                    r"\text{Acid} + \text{Base} \rightarrow \text{Salt} + \text{Water}"
                ).scale(0.9).next_to(beaker, UP, buff=0.5)
                # Bubbles for fizz effect
                bubbles = VGroup()
                for _ in range(15):
                    r = 0.05 + 0.05 * np.random.random()
                    b = Circle(radius=r, color=WHITE, fill_opacity=0.5, stroke_width=1)
                    # Random position within the beaker area
                    x_pos = (np.random.random() - 0.5) * 2
                    y_pos = -2 + np.random.random() * 1.5
                    b.move_to(RIGHT * x_pos + UP * y_pos)
                    bubbles.add(b)
                # 2. Animations
                # Intro: Fade in Beaker and Bottles (3s)
                self.play(
                    Create(beaker),
                    FadeIn(acid_bottle, shift=RIGHT),
                    FadeIn(base_bottle, shift=LEFT),
                    run_time=2,
                    rate_func=smooth
                )
                self.wait(1)
                # Pouring Action (5s)
                # Move bottles to beaker rim and rotate
                self.play(
                    acid_bottle.animate.move_to(beaker.get_corner(UL) + UP + LEFT).rotate(-PI/4),
                    base_bottle.animate.move_to(beaker.get_corner(UR) + UP + RIGHT).rotate(PI/4),
                    run_time=1.5,
                    rate_func=smooth
                )
                # Update streams start points based on rotated bottles
                stream_left_start = acid_bottle[1].get_center() # Neck center
                stream_right_start = base_bottle[1].get_center()
                stream_left.put_start_and_end_on(stream_left_start, beaker.get_bottom() + LEFT*0.5)
                stream_right.put_start_and_end_on(stream_right_start, beaker.get_bottom() + RIGHT*0.5)
                # Show streams and fill beaker
                target_liquid = Rectangle(
                    width=beaker_width - 0.2, 
                    height=2.5, 
                    fill_color=PURPLE, 
                    fill_opacity=0.8, 
                    stroke_width=0
                ).move_to(beaker_bottom.get_center() + UP * 1.25)
                self.play(
                    FadeIn(stream_left),
                    FadeIn(stream_right),
                    Transform(liquid_in_beaker, target_liquid),
                    run_time=3,
                    rate_func=linear
                )
                # Stop Pouring (1s)
                self.play(
                    FadeOut(stream_left),
                    FadeOut(stream_right),
                    acid_bottle.animate.rotate(PI/4).shift(LEFT*2),
                    base_bottle.animate.rotate(-PI/4).shift(RIGHT*2),
                    run_time=1
                )
                # Reaction: Color Change & Fizz (5s)
                # Change purple (mix) to Teal (Salt water)
                salt_water = target_liquid.copy().set_fill(TEAL, opacity=0.6)
                # Add bubbles to scene before animating them
                self.add(bubbles)
                self.play(
                    Transform(liquid_in_beaker, salt_water),
                    LaggedStart(
                        *[
                            VGroup(b).animate.shift(UP * 1.5).set_opacity(0)
                            for b in bubbles
                        ],
                        lag_ratio=0.1
                    ),
                    run_time=3,
                    rate_func=linear
                )
                # Text Overlay (4.7s)
                self.play(Write(title_text), run_time=1.5)
                self.play(Write(equation), run_time=2)
                self.wait(1.2)
        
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
