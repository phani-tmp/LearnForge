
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
                # Setup the expert grid (8x8 = 64 experts)
        # Experts are represented as squares
        expert_size = 0.6
        expert_buff = 0.15
        grid_group = VGroup()
        for i in range(64):
            # Default state: Active/Ready (Blue)
            sq = Square(side_length=expert_size)
            sq.set_stroke(WHITE, 1)
            sq.set_fill(BLUE_E, 0.5)
            grid_group.add(sq)
        grid_group.arrange_in_grid(rows=8, cols=8, buff=expert_buff)
        grid_group.move_to(ORIGIN).shift(UP * 0.5)
        # Title
        title_text = MathTex(r"\text{The Bottleneck: Unbalanced Workload}")
        title_text.to_edge(UP)
        title_text.set_color(YELLOW)
        # 1. Intro: Show the massive company (grid of experts)
        self.play(
            Write(title_text),
            FadeIn(grid_group, lag_ratio=0.05),
            run_time=3
        )
        self.wait(1)
        # 2. Define the "Popular" experts (The Bottleneck)
        # Let's pick two distinct experts to be the "hotspots"
        target_indices = [27, 36] 
        target_experts = VGroup(grid_group[target_indices[0]], grid_group[target_indices[1]])
        # Define the "Idle" experts (everyone else)
        idle_experts = VGroup()
        for i in range(64):
            if i not in target_indices:
                idle_experts.add(grid_group[i])
        # 3. Create the Data Stream (Tokens)
        # Represented as small glowing dots coming from the DOWN
        stream_start = DOWN * 3.5
        num_tokens = 40
        tokens = VGroup()
        token_animations = []
        # Logic: Tokens fly towards the two target experts
        for i in range(num_tokens):
            dot = Circle(radius=0.08, color=YELLOW, fill_opacity=1)
            dot.move_to(stream_start + RIGHT * np.random.uniform(-4, 4)) # Spread out start
            # Randomly assign to one of the two targets
            target = target_experts[i % 2]
            # Create animation: Move to target, then fade
            # We use a succession: Move -> Wait (pile up) -> Fade
            move = dot.animate(rate_func=linear, run_time=2).move_to(target.get_center())
            tokens.add(dot)
            # We will play these using LaggedStart
            token_animations.append(move)
        # 4. Animate the "Traffic Jam"
        # As tokens arrive, targets turn RED (overwhelmed), others turn GREY (idle)
        # Prepare state changes
        overwhelmed_state = target_experts.animate.set_fill(RED, 1).set_stroke(RED_A, 3).scale(1.1)
        idle_state = idle_experts.animate.set_fill(GREY_E, 0.2).set_stroke(GREY, 0.5)
        # Text for the phenomenon
        collapse_text = MathTex(r"\text{Routing Collapse}")
        collapse_text.set_color(RED).scale(1.5).move_to(ORIGIN)
        collapse_bg = SurroundingRectangleangle(collapse_text, color=BLACK, fill_opacity=0.8)
        collapse_group = VGroup(collapse_bg, collapse_text)
        # Animation Sequence
        # A. Start the stream
        self.add(tokens) # Add tokens to scene (initially off-screen or at start)
        # B. Animate flow and transformation simultaneously
        self.play(
            AnimationGroup(
                *token_animations,
                lag_ratio=0.1 # Tokens stream in one by one
            ),
            overwhelmed_state,
            idle_state,
            run_time=8
        )
        # C. Visualize the "Pile Up" / Traffic Jam
        # Wiggle the red squares to show stress
        self.play(
            Wiggle(target_experts, scale_value=1.2, rotation_angle=0.05 * TAU),
            run_time=2
        )
        # 5. Emphasize the "Sleeping" / Idle experts
        # Add "Zzz" to a few random idle experts
        zzz_group = VGroup()
        random.seed(42) # For reproducibility
        sample_idle_indices = random.sample(range(len(idle_experts)), 8)
        for idx in sample_idle_indices:
            z_text = MathTex(r"Z_{zz}").scale(0.5).set_color(GREY_B)
            z_text.move_to(idle_experts[idx].get_center())
            zzz_group.add(z_text)
        self.play(
            FadeIn(zzz_group, lag_ratio=0.2),
            run_time=3
        )
        # 6. Final Label: Routing Collapse
        self.play(
            FadeIn(collapse_group),
            run_time=2
        )
        # 7. Hold for narration "Destroys efficiency"
        self.wait(5.26) 
        # Cleanup dots for cleanliness (optional, but good for transition)
        self.play(FadeOut(tokens), run_time=1)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 24.26
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
