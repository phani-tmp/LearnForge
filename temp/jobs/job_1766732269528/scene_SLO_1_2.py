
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
                # Scene 1: Introduction to DeepSeek-V3: Defining the 671B Parameter Mixture-of-Experts Model - Part 2
        # Create the experts (clusters of neurons)
        experts = VGroup()
        num_experts = 8
        dots_per_expert = 25
        cluster_radius = 0.6
        layout_radius = 3.0
        # Define centers for the clusters in a circle
        centers = [
            (layout_radius * np.cos(theta), layout_radius * np.sin(theta), 0)
            for theta in np.linspace(0, 2 * np.pi, num_experts, endpoint=False)
        ]
        # Generate dots for each expert
        expert_groups = []
        all_dots = VGroup()
        for i, center in enumerate(centers):
            expert_group = VGroup()
            for _ in range(dots_per_expert):
                # Random position within cluster
                offset = np.array([
                    random.uniform(-cluster_radius, cluster_radius),
                    random.uniform(-cluster_radius, cluster_radius),
                    0
                ])
                # Make it roughly circular cluster
                if np.linalg.norm(offset) > cluster_radius:
                    offset = offset / np.linalg.norm(offset) * cluster_radius
                dot = Dot(point=np.array(center) + offset, radius=0.06, color=TEAL)
                expert_group.add(dot)
                all_dots.add(dot)
            experts.add(expert_group)
            expert_groups.append(expert_group) # Store for indexing
        # Center the whole network
        experts.move_to(ORIGIN)
        # 1. Establish the "Massive Network" from previous clip (Bright State)
        # Narration Start: "Here is the core innovation..."
        self.play(
            FadeIn(experts, lag_ratio=0.1),
            run_time=2,
            rate_func=linear
        )
        # 2. The network dims
        # Narration: "...for every token—or word part..."
        self.play(
            experts.animate.set_color(GREY).set_opacity(0.2),
            run_time=2,
            rate_func=smooth
        )
        # 3. Stream of input text enters
        # Narration: "...that the model generates..."
        input_token = MathTex(r"\text{Token}", color=WHITE).scale(0.8)
        input_token.move_to(LEFT * 6)
        input_box = SurroundingRectangle(input_token, color=WHITE, buff=0.2)
        token_group = VGroup(input_token, input_box)
        # Move token to the center (The "Router")
        self.play(
            token_group.animate.move_to(ORIGIN),
            run_time=2,
            rate_func=smooth
        )
        # 4. Activation of specific clusters
        # Narration: "...it only activates 37 billion parameters."
        # We select two "experts" to activate (e.g., index 2 and 6)
        active_indices = [2, 6]
        active_colors = [BLUE, ORANGE]
        activation_lines = VGroup()
        active_experts_group = VGroup()
        for idx, color in zip(active_indices, active_colors):
            target_expert = expert_groups[idx]
            # Create routing line
            line = Line(ORIGIN, target_expert.get_center(), color=color)
            activation_lines.add(line)
            # Prepare expert for activation
            active_experts_group.add(target_expert)
        # Animate routing lines extending
        self.play(
            Create(activation_lines),
            run_time=1.5,
            rate_func=linear
        )
        # Light up the specific clusters
        # Narration: "Think of it like a massive hospital..."
        animations = []
        for i, idx in enumerate(active_indices):
            color = active_colors[i]
            # Transform specific dots to be bright and colored
            animations.append(
                expert_groups[idx].animate.set_color(color).set_opacity(1).scale(1.1)
            )
        # Fade out the token at center as it is "processed"
        animations.append(FadeOut(token_group, scale=0.5))
        animations.append(FadeOut(activation_lines))
        self.play(*animations, run_time=2, rate_func=smooth)
        # 5. Text Overlay and Explanation
        # Narration: "...routed to just the few specialists you need."
        stats_eq = MathTex(
            r"\frac{\mathbf{37B} \text{ Activated}}{\mathbf{671B} \text{ Total}}",
            font_size=48
        )
        stats_eq.to_edge(UP, buff=1.0)
        stats_eq[0][0:3].set_color(YELLOW) # 37B
        stats_eq[0][12:16].set_color(GREY_B) # 671B
        self.play(Write(stats_eq), run_time=2)
        # 6. Dynamic selection visualization
        # Narration: "DeepSeek-V3 does exactly this, dynamically selecting specific 'expert' neural pathways..."
        # Pulse the active experts to emphasize them
        self.play(
            expert_groups[active_indices[0]].animate.scale(1.1),
            expert_groups[active_indices[1]].animate.scale(1.1),
            rate_func=lambda t: np.sin(t * np.pi), # Simple pulse
            run_time=2
        )
        # Show that others remain dark (Highlight contrast)
        # We can do this by creating a subtle box around the active ones or just waiting
        # Narration: "...for each piece of information."
        # Create labels for the active clusters
        label1 = MathTex(r"\text{Expert A}", color=BLUE).next_to(expert_groups[active_indices[0]], OUT)
        label2 = MathTex(r"\text{Expert B}", color=ORANGE).next_to(expert_groups[active_indices[1]], OUT)
        self.play(
            FadeIn(label1, shift=UP * 0.2),
            FadeIn(label2, shift=UP * 0.2),
            run_time=2
        )
        # Hold the final state to fill the time for the analogy narration
        self.wait(12) 
        # Final cleanup for next scene
        self.play(
            FadeOut(experts),
            FadeOut(stats_eq),
            FadeOut(label1),
            FadeOut(label2),
            run_time=1
        )
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 27.668
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
