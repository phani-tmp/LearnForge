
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
                # Scene 2: The Architecture: DeepSeekMoE and Mixture-of-Experts - Part 4
        # Visualizing the transition from Coarse-Grained Experts to Fine-Grained Experts
        # Define colors and constants
        expert_colors = [BLUE, TEAL, GREEN, YELLOW, GOLD, RED, MAROON, PURPLE]
        shatter_colors = [BLUE_A, TEAL_A, GREEN_A, YELLOW_A, GOLD_A, RED_A, MAROON_A, PURPLE_A]
        # 1. SETUP STANDARD MOE (The 8 Large Blocks)
        # Create 8 large squares representing "Standard Experts"
        large_experts = VGroup()
        for i in range(8):
            # Create a block
            sq = Square(side_length=1.2)
            sq.set_fill(expert_colors[i % len(expert_colors)], opacity=0.5)
            sq.set_stroke(WHITE, 2)
            # Add a label inside (e.g., E1, E2...)
            label = MathTex(f"E_{{{i+1}}}")
            label.scale(0.8)
            label.move_to(sq.get_center())
            expert_group = VGroup(sq, label)
            large_experts.add(expert_group)
        # Arrange them in 2 rows of 4
        large_experts.arrange_in_grid(rows=2, cols=4, buff=0.5)
        large_experts.shift(UP * 0.5)
        # Label for Standard MoE
        label_standard = MathTex(r"\text{Traditional MoE: Coarse-Grained Experts}")
        label_standard.next_to(large_experts, UP, buff=0.5)
        label_standard.set_color(BLUE)
        # 2. SETUP DEEPSEEK MOE (The Shards)
        # We will create a VGroup of shards that corresponds to the positions of the large experts
        all_shards = VGroup()
        shard_size = 1.2 / 3  # Breaking each large square into a 3x3 grid (9 shards per expert)
        for i, expert_group in enumerate(large_experts):
            # Get the square from the group (index 0)
            parent_sq = expert_group[0] 
            base_color = expert_colors[i % len(expert_colors)]
            # Create 9 mini-experts per large expert
            local_shards = VGroup()
            for _ in range(9):
                shard = Square(side_length=shard_size - 0.05) # Slight gap
                shard.set_fill(base_color, opacity=0.8)
                shard.set_stroke(WHITE, 1)
                local_shards.add(shard)
            # Arrange them in a grid and move to the parent position
            local_shards.arrange_in_grid(rows=3, cols=3, buff=0.02)
            local_shards.move_to(parent_sq.get_center())
            all_shards.add(local_shards)
        # Flatten the structure for easier manipulation later
        flat_shards = VGroup(*[shard for sublist in all_shards for shard in sublist])
        # Label for DeepSeek MoE
        label_deepseek = MathTex(r"\text{DeepSeekMoE: Fine-Grained Experts}")
        label_deepseek.move_to(label_standard.get_center())
        label_deepseek.set_color(TEAL)
        # 3. ANIMATION SEQUENCE
        # Phase 1: Show Standard MoE (0s - 5s)
        self.play(
            Write(label_standard),
            FadeIn(large_experts, shift=UP),
            run_time=2
        )
        self.wait(3)
        # Phase 2: The Shattering (5s - 12s)
        # "DeepSeek breaks these down into much finer-grained, smaller experts."
        self.play(
            Transform(label_standard, label_deepseek),
            ReplacementTransform(large_experts, flat_shards),
            run_time=3,
            rate_func=linear
        )
        # Randomize colors slightly to show "Hyper-specialization" / Diversity
        random_colors = [BLUE, TEAL, GREEN, YELLOW, GOLD, RED]
        self.play(
            *[shard.animate.set_fill(random_colors[i % len(random_colors)]) for i, shard in enumerate(flat_shards)],
            run_time=2,
            rate_func=smooth
        )
        self.wait(2)
        # Phase 3: The Puzzle / Flexible Combination (12s - 20s)
        # "Think of it as having a team of hyper-specialized freelancers..."
        # Define a "Problem" shape (A complex puzzle piece shape using a grid of positions)
        # We will construct a "Cross" or "Plus" shape in the ORIGIN
        puzzle_slots = VGroup()
        center_point = DOWN * 1.5
        # Create a layout for the puzzle piece (a 3x3 grid minus corners = a plus sign)
        # Actually, let's do a Tetris-like 'T' shape and an 'L' shape interlocking
        # Coordinates relative to ORIGIN
        offsets = [
            UP, ORIGIN, DOWN, LEFT, RIGHT, # Plus shape
            UP+RIGHT, UP+LEFT # Making it a bit bulkier
        ]
        target_positions = []
        for off in offsets:
            target_positions.append(center_point + off * shard_size * 1.1)
        # Highlight active shards (Selection)
        # We pick specific shards to solve the "problem"
        active_shards = VGroup()
        inactive_shards = VGroup()
        # Naive split for animation purposes
        for i, shard in enumerate(flat_shards):
            if i < len(target_positions):
                active_shards.add(shard)
            else:
                inactive_shards.add(shard)
        # Text for the metaphor
        problem_text = MathTex(r"\text{Complex Problem}")
        problem_text.move_to(center_point + UP * 2.5)
        self.play(
            Write(problem_text),
            # Dim the inactive ones and push them back
            inactive_shards.animate.set_opacity(0.2).scale(0.8),
            run_time=1.5
        )
        # Move active shards to form the puzzle shape
        animations = []
        for i, shard in enumerate(active_shards):
            target = target_positions[i]
            animations.append(shard.animate.move_to(target).set_stroke(YELLOW, 2).set_fill(opacity=1))
        self.play(*animations, run_time=3, rate_func=smooth)
        # Phase 4: Dynamic Rearrangement (20s - 26s)
        # "Allows for much more flexible and precise combinations."
        # Change the shape to a different configuration (e.g., a Line) to show flexibility
        line_positions = []
        start_x = -2.0
        for i in range(len(active_shards)):
            line_positions.append(DOWN * 1.5 + RIGHT * (start_x + i * shard_size * 1.1))
        shape_change_anims = []
        for i, shard in enumerate(active_shards):
            shape_change_anims.append(shard.animate.move_to(line_positions[i]).set_color(GREEN))
        problem_text_2 = MathTex(r"\text{Flexible Solutions}")
        problem_text_2.move_to(problem_text)
        self.play(
            Transform(problem_text, problem_text_2),
            *shape_change_anims,
            run_time=3,
            rate_func=smooth
        )
        self.wait(3)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 26.06
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
