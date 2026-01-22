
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
        # 1. Setup Original Data (Database)
        # ---------------------------------
        # Define colors for distinct patient records
        row_colors = [RED, GREEN, BLUE, YELLOW, PURPLE]
        row_height = 0.5
        row_width = 3.0
        original_rows = VGroup()
        for i, color in enumerate(row_colors):
            # Create a rectangle for the row
            rect = Rectangle(
                height=row_height, 
                width=row_width, 
                fill_color=color, 
                fill_opacity=0.8, 
                stroke_color=WHITE, 
                stroke_width=2
            )
            # Add simple visual representation of text/data fields inside
            lines = VGroup(
                Line(LEFT*1.2, RIGHT*1.2, stroke_color=BLACK, stroke_width=2).shift(UP*0.1),
                Line(LEFT*1.2, RIGHT*0.5, stroke_color=BLACK, stroke_width=2).shift(DOWN*0.1)
            )
            lines.move_to(rect.get_center())
            row = VGroup(rect, lines)
            original_rows.add(row)
        # Arrange rows vertically
        original_rows.arrange(DOWN, buff=0.05)
        # Create container border
        db_border = Rectangle(
            height=original_rows.height + 0.5, 
            width=original_rows.width + 0.5, 
            color=GREY
        )
        db_border.move_to(original_rows.get_center())
        # Label
        db_label = Text("Original Patient Data", font_size=24).next_to(db_border, UP)
        # Group everything and position on LEFT
        original_group = VGroup(db_border, original_rows, db_label)
        original_group.to_edge(LEFT, buff=1.0)
        # 2. Setup Buckets (Subsets)
        # --------------------------
        bucket_height = 2.2
        bucket_width = 2.5
        buckets = VGroup()
        bucket_labels = VGroup()
        for i in range(3):
            b = Rectangle(height=bucket_height, width=bucket_width, color=WHITE)
            l = Text(f"Subset {i+1}", font_size=20)
            buckets.add(b)
            bucket_labels.add(l)
        buckets.arrange(DOWN, buff=1.2)
        buckets.to_edge(RIGHT, buff=1.5)
        # Position labels above each bucket
        for i, b in enumerate(buckets):
            bucket_labels[i].next_to(b, UP, buff=0.1)
        right_group = VGroup(buckets, bucket_labels)
        # 3. Animation Sequence
        # ---------------------
        # Intro: Fade in database and empty buckets
        self.play(FadeIn(original_group), FadeIn(right_group), run_time=1.5)
        self.wait(0.5)
        # Bootstrap Logic for Bucket 1 (Detailed Animation)
        # We will pick: Blue (idx 2), Red (idx 0), Blue (idx 2 - DUPLICATE), Purple (idx 4)
        indices_to_pick = [2, 0, 2, 4]
        target_bucket = buckets[0]
        # Loop through picks
        for i, idx in enumerate(indices_to_pick):
            source_row = original_rows[idx]
            # 1. Highlight the source row to show selection
            self.play(
                source_row.animate.scale(1.1).set_stroke(color=YELLOW, width=4), 
                run_time=0.3
            )
            # 2. Create a copy for the animation
            row_copy = source_row.copy()
            row_copy.scale(1/1.1) # Reset scale from the highlight
            self.add(row_copy) # Add to scene on top of original
            # 3. Calculate destination in the bucket
            # Stack upwards: bottom + margin + (height * index)
            target_pos = target_bucket.get_bottom() + UP * (0.4 * i + 0.35)
            # 4. Animate the copy moving to the bucket and scaling down
            self.play(
                row_copy.animate.scale(0.6).move_to(target_pos),
                source_row.animate.scale(1/1.1).set_stroke(color=WHITE, width=2), # Reset source
                run_time=0.7
            )
            # Special Visual for the Duplicate (Index 2 appears again at i=2)
            if i == 2:
                dup_text = Text("Duplicate Allowed!", font_size=20, color=YELLOW)
                dup_text.next_to(target_bucket, LEFT)
                self.play(FadeIn(dup_text), run_time=0.4)
                self.wait(0.4)
                self.play(FadeOut(dup_text), run_time=0.4)
        self.wait(0.3)
        # Fast fill for Buckets 2 and 3
        # To show "generating multiple training sets" quickly
        # Bucket 2 samples: Green, Green, Yellow, Red
        b2_indices = [1, 1, 3, 0] 
        # Bucket 3 samples: Purple, Blue, Yellow, Yellow
        b3_indices = [4, 2, 3, 3] 
        fill_anims = []
        # Function to generate animations for bulk filling
        def prepare_fill(bucket_idx, indices):
            t_bucket = buckets[bucket_idx]
            for k, row_idx in enumerate(indices):
                s_row = original_rows[row_idx]
                c_row = s_row.copy()
                self.add(c_row)
                t_pos = t_bucket.get_bottom() + UP * (0.4 * k + 0.35)
                # Add animation to list
                fill_anims.append(
                    c_row.animate.scale(0.6).move_to(t_pos)
                )
        prepare_fill(1, b2_indices)
        prepare_fill(2, b3_indices)
        # Execute all fast fill animations
        self.play(*fill_anims, run_time=2.0, lag_ratio=0.05)
        # Final concept text
        final_text = Text("Bagging: Bootstrap Aggregating", font_size=32, color=BLUE)
        final_text.move_to(ORIGIN).to_edge(DOWN, buff=0.5)
        self.play(Write(final_text), run_time=1.5)
        # Hold to fill remaining time (Total approx 14s)
        self.wait(2.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 14.084
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
