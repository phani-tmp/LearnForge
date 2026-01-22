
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
        
        # Main Content
        # Setup the visual style
        background_color = BLACK
        # 1. Create Test Tubes
        # Helper function to create a tube shape (VGroup of lines and arc)
        def get_tube(pos):
            left_wall = Line(UP * 1.5, DOWN * 1.5).move_to(pos + LEFT * 0.5)
            right_wall = Line(UP * 1.5, DOWN * 1.5).move_to(pos + RIGHT * 0.5)
            bottom_arc = Arc(radius=0.5, start_angle=PI, angle=PI).move_arc_center_to(pos + DOWN * 1.5)
            tube = VGroup(left_wall, right_wall, bottom_arc).set_color(WHITE).set_stroke(width=6)
            return tube
        # Position tubes
        left_pos = LEFT * 2
        right_pos = RIGHT * 2
        tube_left = get_tube(left_pos)
        tube_right = get_tube(right_pos)
        # 2. Create Liquids
        # Liquid needs to fit inside the tube (width=1.0)
        # We use RoundedRectangle for the bottom curvature
        liquid_color = TEAL_C
        # Right liquid (Full)
        liquid_right = RoundedRectangle(corner_radius=0.5, height=3.5, width=1.0)
        liquid_right.set_fill(liquid_color, opacity=0.8).set_stroke(width=0)
        # Align bottom of liquid to bottom of tube (inside the arc)
        liquid_right.move_to(right_pos + DOWN * 1.5 + UP * (3.5/2) - UP * 0.5) 
        # Adjusting alignment manually to fit the U-shape perfectly
        liquid_right.align_to(tube_right[2], DOWN)
        # Left liquid (Half-full initially)
        liquid_left = RoundedRectangle(corner_radius=0.5, height=1.75, width=1.0)
        liquid_left.set_fill(liquid_color, opacity=0.8).set_stroke(width=0)
        liquid_left.align_to(tube_left[2], DOWN)
        # Create a dashed line indicating the target level (Meniscus)
        target_level_y = liquid_right.get_top()[1]
        meniscus_line = DashedLine(
            start=LEFT * 3.5, 
            end=RIGHT * 3.5, 
            color=YELLOW
        ).move_to(UP * target_level_y)
        meniscus_text = Text("Target Level", font_size=24, color=YELLOW).next_to(meniscus_line, UP)
        # Groupings
        setup_left = VGroup(tube_left, liquid_left)
        setup_right = VGroup(tube_right, liquid_right)
        # 3. Indicators (X and Check)
        red_x = VGroup(
            Line(UL, DR), Line(UR, DL)
        ).set_color(RED).scale(2).move_to(ORIGIN)
        green_check = VGroup(
            Line(LEFT, DOWN + RIGHT * 0.5),
            Line(DOWN + RIGHT * 0.5, UP * 2 + RIGHT * 2)
        ).set_color(GREEN).scale(0.8).move_to(ORIGIN)
        # 4. Main Text
        main_text = Text("MATCH THE MASS", font_size=48, weight="BOLD", color=WHITE)
        main_text.to_edge(UP)
        # --- ANIMATION SEQUENCE (approx 14.42s) ---
        # 0s - 2s: Introduce the setup
        self.play(
            FadeIn(setup_left),
            FadeIn(setup_right),
            run_time=1.5
        )
        self.wait(0.5)
        # 2s - 4.5s: Show the problem (Imbalance)
        self.play(Create(red_x), run_time=0.8)
        self.wait(1.7) # Narration: "imbalance remains."
        # 4.5s - 9.5s: Correcting the imbalance
        # Remove X, Show target line, Fill liquid
        self.play(
            FadeOut(red_x),
            Create(meniscus_line),
            FadeIn(meniscus_text),
            run_time=1.0
        )
        # Animate liquid filling up
        # We stretch the liquid_left to match the height of liquid_right
        # about_edge=DOWN ensures it grows from the bottom up
        self.play(
            liquid_left.animate.stretch_to_fit_height(3.5, about_edge=DOWN),
            run_time=3.0,
            rate_func=smooth
        )
        self.wait(1.0)
        # 9.5s - 11.5s: Success confirmation
        self.play(
            FadeOut(meniscus_line),
            FadeOut(meniscus_text),
            Create(green_check),
            run_time=1.0
        )
        self.wait(1.0)
        # 11.5s - 14.5s: Final Reinforcement Text
        self.play(
            Transform(green_check, main_text), # Transform check into text for smooth flow
            run_time=1.5
        )
        self.wait(1.5)
        # Fade out everything at the very end
        self.play(
            FadeOut(setup_left),
            FadeOut(setup_right),
            FadeOut(green_check), # Note: green_check is now main_text due to Transform
            run_time=0.5
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.42
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
