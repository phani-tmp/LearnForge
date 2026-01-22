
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
try:
    from manim_chemistry import *
except ImportError:
    pass

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # ---------------------------------------------------------
        # CONFIGURATION & ASSETS
        # ---------------------------------------------------------
        # Colors
        col_healthy = GREEN
        col_risk = RED
        col_node = WHITE
        # Narration timing alignment
        # Total time: ~14s
        # ---------------------------------------------------------
        # 1. SETUP: ROOT NODE (DATA SOURCE)
        # ---------------------------------------------------------
        # Create the root node container
        root_circle = Circle(radius=1.0, color=WHITE, stroke_width=2).move_to(UP * 2.5)
        root_label = Text("Training Data", font_size=20).next_to(root_circle, UP, buff=0.1)
        # Create dots inside the root (Mixed state)
        dots_group = VGroup()
        num_dots = 40
        # Generate random positions within the circle
        for i in range(num_dots):
            # Random polar coordinates for circle distribution
            angle = random.random() * TAU
            # sqrt(random) for uniform distribution in circle
            r = 0.8 * random.random()**0.5
            pos = root_circle.get_center() + np.array([
                r * np.cos(angle),
                r * np.sin(angle),
                0
            ])
            # 50/50 split of red/green
            color = col_risk if i % 2 == 0 else col_healthy
            dot = Dot(point=pos, color=color, radius=0.06)
            dots_group.add(dot)
        self.play(
            Create(root_circle),
            FadeIn(dots_group),
            Write(root_label),
            run_time=1.5
        )
        # ---------------------------------------------------------
        # 2. THE SPLIT SCENARIOS
        # ---------------------------------------------------------
        # Left Side: Low Importance (Messy Split)
        left_arrow = Arrow(root_circle.get_bottom(), DL * 2 + LEFT, buff=0.1, color=WHITE)
        left_label = Text("Weak Feature", font_size=24, color=WHITE).next_to(left_arrow.get_end(), UP)
        # Right Side: High Importance (Clean Split)
        right_arrow = Arrow(root_circle.get_bottom(), DR * 2 + RIGHT, buff=0.1, color=YELLOW)
        right_label = Text("Strong Feature", font_size=24, color=YELLOW).next_to(right_arrow.get_end(), UP)
        self.play(
            GrowArrow(left_arrow),
            Write(left_label),
            GrowArrow(right_arrow),
            Write(right_label),
            run_time=1.5
        )
        # ---------------------------------------------------------
        # 3. ANIMATING THE DOTS SPLITTING
        # ---------------------------------------------------------
        # Create copies of dots for the animation
        left_dots = dots_group.copy()
        right_dots = dots_group.copy()
        # Targets for Left (Messy) - Two piles, both mixed
        left_pile_1 = VGroup() # Left-Left
        left_pile_2 = VGroup() # Left-Right
        # Targets for Right (Clean) - Two piles, separated by color
        right_pile_risk = VGroup() # Right-Left (Red)
        right_pile_healthy = VGroup() # Right-Right (Green)
        # Define locations
        loc_ll = DL * 2 + LEFT * 2
        loc_lr = DL * 2 + LEFT * 0.5
        loc_rl = DR * 2 + RIGHT * 0.5
        loc_rr = DR * 2 + RIGHT * 2
        # Containers for visual reference
        containers = VGroup()
        for loc in [loc_ll, loc_lr, loc_rl, loc_rr]:
            containers.add(Circle(radius=0.6, color=WHITE, stroke_opacity=0.5).move_to(loc))
        self.play(FadeIn(containers), run_time=1)
        # Calculate target positions
        left_anims = []
        right_anims = []
        for i, dot in enumerate(left_dots):
            # LEFT SCENARIO: Random messy split
            target_center = loc_ll if random.choice([True, False]) else loc_lr
            # Random offset in target
            angle = random.random() * TAU
            r = 0.4 * random.random()**0.5
            offset = np.array([r * np.cos(angle), r * np.sin(angle), 0])
            left_anims.append(dot.animate.move_to(target_center + offset))
        for i, dot in enumerate(right_dots):
            # RIGHT SCENARIO: Clean split based on color
            if dot.color == col_risk:
                target_center = loc_rl # Red pile
            else:
                target_center = loc_rr # Green pile
            # Random offset in target
            angle = random.random() * TAU
            r = 0.4 * random.random()**0.5
            offset = np.array([r * np.cos(angle), r * np.sin(angle), 0])
            right_anims.append(dot.animate.move_to(target_center + offset))
        # Execute the split animation
        # "The Random Forest classifier calculates this importance..."
        self.play(
            AnimationGroup(*left_anims, lag_ratio=0.02),
            AnimationGroup(*right_anims, lag_ratio=0.02),
            run_time=3.0
        )
        # ---------------------------------------------------------
        # 4. SCORING / IMPORTANCE VISUALIZATION
        # ---------------------------------------------------------
        # "Features that create the cleanest separation..."
        # Visual cues for purity
        # Left side: Question marks / Low score
        imp_text_left = Text("Importance:", font_size=20).next_to(loc_ll, DOWN * 3).shift(RIGHT * 0.75)
        # Replaced DecimalNumber with Text to avoid LaTeX
        score_left = Text("0.15", font_size=24, color=WHITE).next_to(imp_text_left, RIGHT)
        # Right side: Checkmarks / High score
        imp_text_right = Text("Importance:", font_size=20).next_to(loc_rl, DOWN * 3).shift(RIGHT * 0.75)
        # Replaced DecimalNumber with ValueTracker + Text updater to simulate animation without LaTeX
        score_val = ValueTracker(0.00)
        score_right = Text("0.00", font_size=24, color=YELLOW).next_to(imp_text_right, RIGHT)
        def update_score_text(mob):
            val = score_val.get_value()
            mob.become(Text(f"{val:.2f}", font_size=24, color=YELLOW).move_to(mob.get_center()))
        score_right.add_updater(update_score_text)
        self.play(
            Write(imp_text_left),
            Write(score_left),
            Write(imp_text_right),
            FadeIn(score_right),
            run_time=1.5
        )
        # Highlight the clean split
        clean_box = SurroundingRectangle(VGroup(containers[2], containers[3]), color=YELLOW, buff=0.2)
        messy_box = SurroundingRectangle(VGroup(containers[0], containers[1]), color=WHITE, buff=0.2)
        self.play(
            Create(clean_box),
            Create(messy_box),
            run_time=1.0
        )
        # "...receive the highest scores."
        # Animate the score counting up rapidly
        self.play(
            score_val.animate.set_value(0.89),
            Flash(score_right, color=YELLOW, line_length=0.2),
            clean_box.animate.set_stroke(width=6),
            run_time=2.0
        )
        score_right.remove_updater(update_score_text)
        # Final label for the concept
        gini_text = Text("Gini Impurity Decreased", font_size=18, color=YELLOW).next_to(clean_box, UP)
        self.play(
            Write(gini_text),
            run_time=1.5
        )
        self.wait(1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.156
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
