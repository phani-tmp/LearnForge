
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
        # 1. SETUP DATA AND OBJECTS
        # ---------------------------------------------------------
        # Define the features and their "importance" (target height)
        # Format: (Label, Initial_Index, Importance_Score/Height, Color_Group)
        # Colors mapped to allowed set: BLUE, GREEN, YELLOW, RED, WHITE
        features_data = [
            ("Age", 0, 2.0, BLUE),
            ("Glucose", 1, 3.5, GREEN),   # Adjusted color
            ("BP", 2, 1.5, BLUE),
            ("Op Time", 3, 6.5, RED),     # High Importance
            ("Weight", 4, 6.0, YELLOW),   # Adjusted color
            ("BMI", 5, 3.0, GREEN),       # Adjusted color
            ("Insulin", 6, 2.5, GREEN)
        ]
        # Create a VGroup for all columns
        columns_group = VGroup()
        column_objects = [] # To access individual columns later
        # Create the visual elements for each feature
        for label_text, idx, importance, col_color in features_data:
            # The Bar
            bar = Rectangle(width=0.8, height=1.5, color=col_color, fill_opacity=0.5)
            bar.set_stroke(col_color, width=2)
            # The Label (Unicode text)
            label = Text(label_text, font_size=20, color=WHITE)
            label.next_to(bar, DOWN, buff=0.2)
            # Group them
            col_group = VGroup(bar, label)
            # Assign a custom attribute to store importance for later
            col_group.target_height = importance
            col_group.bar_ref = bar # Reference to the rect for stretching
            col_group.label_ref = label # Reference to label for moving
            column_objects.append(col_group)
            columns_group.add(col_group)
        # 2. INITIAL STATE: "Floating in 3D Space"
        # ---------------------------------------------------------
        # We simulate 3D floating by randomizing positions and scaling
        for col in columns_group:
            x_pos = random.uniform(-6, 6)
            y_pos = random.uniform(-2, 2)
            scale_factor = random.uniform(0.5, 1.2)
            col.move_to([x_pos, y_pos, 0])
            col.scale(scale_factor)
            col.set_opacity(0.0) # Start invisible
        # Title
        title = Text("DiabCompSepsAI: Feature Analysis", font_size=36, color=BLUE)
        title.to_edge(UP)
        # 3. ANIMATION SEQUENCE
        # ---------------------------------------------------------
        # Scene Start: Fade in floating data (2s)
        self.play(
            FadeIn(columns_group, shift=UP),
            Write(title),
            run_time=2
        )
        # Align columns for analysis (Simulate gathering data) (2s)
        # Arrange them in a neat row at the bottom
        self.play(
            columns_group.animate.arrange(RIGHT, buff=0.5, aligned_edge=DOWN).to_edge(DOWN, buff=1.5).scale_to_fit_width(12),
            # Reset individual scales (safely handling z=0)
            *[col.animate.scale(1/col.get_center()[2] if col.get_center()[2] != 0 else 1) for col in columns_group],
            run_time=2
        )
        # The "Random Forest" Scanner (3s)
        # A glowing vertical line scanning the features
        scanner = Line(
            start=UP * 3, end=DOWN * 3,
            stroke_width=4, color=YELLOW
        )
        # Fix: Removed .set_shadow() and replaced undefined LEFT_EDGE with LEFT * 6.5
        scanner.move_to(LEFT * 6.5)
        scan_text = Text("Random Forest Scan...", font_size=24, color=YELLOW).next_to(scanner, UP)
        scanner_group = VGroup(scanner, scan_text)
        self.play(FadeIn(scanner_group, run_time=0.5))
        # Animate scanner passing through
        self.play(
            scanner_group.animate.move_to(RIGHT * 6.5), # Fix: Use RIGHT * 6.5 instead of RIGHT_EDGE
            # Subtle flash as scanner passes
            columns_group.animate.set_opacity(1), # Ensure full opacity
            run_time=3,
            rate_func=linear
        )
        self.play(FadeOut(scanner_group, run_time=0.5))
        # 4. REORDERING & IMPORTANCE VISUALIZATION (6s)
        # ---------------------------------------------------------
        # Narration: "...determine which ones have the strongest mathematical influence..."
        # Define sorting logic: Sort by target_height (Importance) descending
        sorted_cols = sorted(column_objects, key=lambda x: x.target_height, reverse=True)
        # Create a target group to visualize where they should go
        # Fix: Use copies to avoid moving the actual objects instantly
        target_group = VGroup(*[c.copy() for c in sorted_cols])
        # We don't display target_group, we just use it to calculate positions
        target_group.arrange(RIGHT, buff=0.5, aligned_edge=DOWN).to_edge(DOWN, buff=1.5).scale_to_fit_width(12)
        # Create animation list
        animations = []
        for i, col in enumerate(sorted_cols):
            # 1. Get target position from the arranged ghost group
            target_pos = target_group[i].get_center()
            # 2. Define the growth animation
            current_bar = col.bar_ref
            current_label = col.label_ref
            target_h = col.target_height
            # Animate the whole group moving to the sorted X position
            animations.append(
                col.animate.move_to(target_pos)
            )
            # Grow animation (Bar only)
            animations.append(
                current_bar.animate.stretch_to_fit_height(target_h).set_fill(opacity=0.8)
            )
            # Adjust label position to stay under the bar
            animations.append(
                current_label.animate.next_to(current_bar, DOWN, buff=0.2)
            )
        # Highlight the top predictors text
        top_predictors_text = Text("Top Predictors: Op Time & Weight", font_size=28, color=RED)
        top_predictors_text.next_to(title, DOWN)
        self.play(
            AnimationGroup(*animations),
            Write(top_predictors_text),
            run_time=4,
            rate_func=smooth
        )
        # Final Highlight Pulse for the top 2
        top_two = VGroup(sorted_cols[0], sorted_cols[1]) # Op Time and Weight
        self.play(
            top_two.animate.scale(1.1),
            run_time=1
        )
        self.play(
            top_two.animate.scale(1/1.1),
            run_time=0.5
        )
        # Hold for final moment
        self.wait(1.5)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.684
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
