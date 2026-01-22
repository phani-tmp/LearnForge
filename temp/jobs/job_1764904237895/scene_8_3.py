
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
        # 1. SETUP ASSETS
        # ---------------------------------------------------------
        # Function to create a standard Decision Tree icon
        def create_tree(scale_factor=1.0):
            # Trunk: Grey Rectangle
            trunk = Rectangle(width=0.2, height=0.5, color=GREY, fill_opacity=1, stroke_width=0)
            # Leaves: Green Triangle
            leaves = Triangle(color=GREEN, fill_opacity=1, stroke_width=0).scale(0.7)
            leaves.next_to(trunk, UP, buff=0)
            # Group them
            tree_group = VGroup(trunk, leaves)
            tree_group.scale(scale_factor)
            return tree_group
        # Initial State: One large tree (from previous scene context)
        single_tree = create_tree(scale_factor=2.5).move_to(ORIGIN)
        # Target State: A dense forest of smaller trees
        forest = VGroup()
        for _ in range(20): # 20 trees for a dense look
            t = create_tree(scale_factor=0.8)
            forest.add(t)
        # Arrange forest in a grid
        forest.arrange_in_grid(rows=4, cols=5, buff=0.6)
        forest.move_to(ORIGIN).shift(UP * 0.5)
        # ---------------------------------------------------------
        # 2. ANIMATION: MULTIPLICATION (0.0s - 3.0s)
        # ---------------------------------------------------------
        # Narration: "The model builds hundreds of different trees, not just one."
        self.add(single_tree)
        self.wait(0.5)
        # Transform single tree into the forest grid
        self.play(
            ReplacementTransform(single_tree, forest),
            run_time=2.5,
            rate_func=smooth
        )
        # ---------------------------------------------------------
        # 3. DATA PREPARATION (3.0s - 5.0s)
        # ---------------------------------------------------------
        # Narration: "Each tree is trained on a random subset of the patient data..."
        # Create "Patient Data" particles at the bottom
        data_particles = VGroup()
        # Using BLUE, RED, YELLOW to represent different features/samples
        colors = [BLUE, RED, YELLOW]
        for i in range(50):
            dot = Dot(radius=0.05, color=random.choice(colors))
            data_particles.add(dot)
        # Arrange dots in a block at the bottom
        data_particles.arrange_in_grid(rows=5, buff=0.1)
        data_particles.to_edge(DOWN, buff=0.5)
        # Label for the data
        data_label = Text("Full Patient Data", font_size=24, color=WHITE)
        data_label.next_to(data_particles, DOWN, buff=0.1)
        self.play(
            FadeIn(data_particles),
            Write(data_label),
            run_time=1.5
        )
        # ---------------------------------------------------------
        # 4. RANDOM SUBSETS STREAMING (5.0s - 10.0s)
        # ---------------------------------------------------------
        # Narration: "...ensuring that no single tree sees the entire picture..."
        # Label for the mechanism
        subset_label = Text("Random Subsets", font_size=32, color=YELLOW)
        subset_label.next_to(data_particles, UP, buff=0.2)
        self.play(Write(subset_label), run_time=1.0)
        # Animate particles flying to random trees
        # We split animations into batches to look like streams
        stream_animations = []
        # Shuffle particles to ensure random color distribution in streams
        particles_list = list(data_particles)
        random.shuffle(particles_list)
        for dot in particles_list:
            # Pick a random tree in the forest as target
            # Use inner logic to pick an index
            target_tree_index = random.randint(0, len(forest) - 1)
            target_tree = forest[target_tree_index]
            # Create movement animation
            # Path arc makes it look like a flow rather than straight lines
            anim = dot.animate(run_time=random.uniform(2.0, 3.5), rate_func=linear).move_to(target_tree.get_center()).set_opacity(0)
            stream_animations.append(anim)
        # Execute the streaming
        self.play(
            *stream_animations,
            FadeOut(data_label),
            run_time=4.0
        )
        # ---------------------------------------------------------
        # 5. DIVERSITY & FINAL STATE (10.0s - 13.55s)
        # ---------------------------------------------------------
        # Narration: "...which creates diversity in the learning process."
        # Change title to represent the outcome
        diversity_text = Text("Diversity in Learning", font_size=40, color=BLUE)
        diversity_text.to_edge(UP)
        # Visual cue for diversity: Trees change leaf shades slightly
        diversity_anims = []
        leaf_colors = [GREEN, TEAL, GREEN_A, GREEN_E, BLUE_E]
        for tree in forest:
            # tree[1] is the leaves (Triangle)
            new_color = random.choice(leaf_colors)
            diversity_anims.append(tree[1].animate.set_color(new_color))
        self.play(
            ReplacementTransform(subset_label, diversity_text),
            *diversity_anims,
            run_time=2.0
        )
        # Hold final state
        self.wait(1.556)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 13.556
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
