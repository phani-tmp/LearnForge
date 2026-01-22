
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
                # Setup positions
        left_pos = LEFT * 3.5
        right_pos = RIGHT * 3.5
        # --- 1. Create Test Tubes ---
        def create_test_tube(position):
            # Tube walls
            left_wall = Line(position + UL * 0.75 + UP * 2, position + DL * 0.75 + DOWN)
            right_wall = Line(position + UR * 0.75 + UP * 2, position + DR * 0.75 + DOWN)
            # Tube bottom (Arc)
            bottom = ArcBetweenPoints(
                start=position + DL * 0.75 + DOWN,
                end=position + DR * 0.75 + DOWN,
                angle=-PI
            )
            tube_outline = VGroup(left_wall, right_wall, bottom).set_stroke(WHITE, 4)
            # Liquid inside (Start as Clear/Water-like)
            liquid_rect = Rectangle(width=1.4, height=2.5).set_stroke(width=0)
            liquid_rect.set_fill(BLUE_A, opacity=0.3) # Clear liquid look
            liquid_rect.move_to(position + DOWN * 0.2)
            # Masking the liquid to fit the round bottom is complex without boolean ops, 
            # so we overlay the tube outline on top of the liquid rect and just round the rect slightly
            liquid_rect.round_corners(radius=0.7)
            return VGroup(liquid_rect, tube_outline)
        # Instantiate objects
        tube_left_group = create_test_tube(left_pos)
        liquid_left = tube_left_group[0]
        tube_right_group = create_test_tube(right_pos)
        liquid_right = tube_right_group[0]
        # Labels
        acid_label = MathTex(r"\text{Acid}").next_to(tube_left_group, DOWN)
        base_label = MathTex(r"\text{Base}").next_to(tube_right_group, DOWN)
        main_title = MathTex(r"\text{Phenolphthalein Test}").to_edge(UP)
        # --- Animation Sequence ---
        # 1. Setup Scene (2s)
        self.play(
            Write(main_title),
            FadeIn(tube_left_group),
            FadeIn(tube_right_group),
            run_time=1.5,
            rate_func=smooth
        )
        self.play(
            Write(acid_label),
            Write(base_label),
            run_time=1.0
        )
        # 2. Add Phenolphthalein Drops (3s)
        # Create drops
        drop_left = Circle(radius=0.1, color=WHITE, fill_opacity=0.8).move_to(left_pos + UP * 3)
        drop_right = Circle(radius=0.1, color=WHITE, fill_opacity=0.8).move_to(right_pos + UP * 3)
        indicator_label = MathTex(r"\text{+ Phenolphthalein}").scale(0.8).move_to(UP * 2)
        self.play(FadeIn(indicator_label), run_time=0.5)
        # Drops falling animation
        self.play(
            FadeIn(drop_left),
            FadeIn(drop_right),
            run_time=0.5
        )
        self.play(
            drop_left.animate.move_to(liquid_left.get_top() + DOWN * 0.5),
            drop_right.animate.move_to(liquid_right.get_top() + DOWN * 0.5),
            run_time=1.5,
            rate_func=linear
        )
        self.play(
            FadeOut(drop_left),
            FadeOut(drop_right),
            run_time=0.2
        )
        # 3. Chemical Reaction / Color Change (3s)
        # Logic: Acid -> No Change (Clear), Base -> Pink
        # Create result text
        res_acid = MathTex(r"\text{Colorless}").scale(0.8).next_to(acid_label, DOWN)
        res_base = MathTex(r"\text{Pink}").scale(0.8).set_color(PINK).next_to(base_label, DOWN)
        self.play(
            # Left liquid pulses slightly but stays clear (simulation of mixing)
            liquid_left.animate.set_fill(BLUE_A, opacity=0.3), 
            # Right liquid turns PINK
            liquid_right.animate.set_fill(PINK, opacity=0.8),
            run_time=2.0,
            rate_func=smooth
        )
        # 4. Final Labels (3s)
        self.play(
            Write(res_acid),
            Write(res_base),
            run_time=1.5
        )
        # Hold for narration to finish (~11.78s total target)
        self.wait(2)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 11.78
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
