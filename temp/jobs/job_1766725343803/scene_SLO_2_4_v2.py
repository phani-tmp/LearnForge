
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
                # 1. Setup - Title and Layout
                title = Text("DeepSeek-V3: Mixture-of-Experts (MoE)", font_size=40, weight=BOLD)
                title.to_edge(UP)
                # Architecture Labels
                input_rect = Rectangle(width=4, height=0.6, color=WHITE, fill_opacity=0.1)
                input_rect.to_edge(DOWN, buff=1.0)
                input_label = Text("Input Hidden State", font_size=24).move_to(input_rect)
                output_rect = Rectangle(width=4, height=0.6, color=WHITE, fill_opacity=0.1)
                output_rect.move_to(UP * 2)
                output_label = Text("Output Hidden State", font_size=24).move_to(output_rect)
                # 2. Expert Groups Definition
                # Shared Experts (Always Active) - Gold
                # Placed on the left
                shared_experts = VGroup()
                for i in range(2):
                    node = Circle(radius=0.35, color=GOLD, fill_opacity=0.5, stroke_width=4)
                    label = MathTex(r"E_{S}", font_size=24, color=GOLD_A).move_to(node)
                    group = VGroup(node, label)
                    shared_experts.add(group)
                shared_experts.arrange(DOWN, buff=0.5)
                shared_experts.move_to(LEFT * 3)
                shared_title = Text("Shared Experts", font_size=24, color=GOLD).next_to(shared_experts, UP)
                # Routed Experts (Selectively Active) - Blue/Grey
                # Placed on the right as a grid
                routed_experts = VGroup()
                for i in range(12): # 3x4 grid
                    node = Circle(radius=0.25, color=GREY, fill_opacity=0.2, stroke_width=2)
                    routed_experts.add(node)
                routed_experts.arrange_in_grid(rows=3, cols=4, buff=0.4)
                routed_experts.move_to(RIGHT * 2.5)
                routed_title = Text("Routed Experts", font_size=24, color=BLUE).next_to(routed_experts, UP)
                # Initial Animation: Reveal Structure
                self.play(Write(title), run_time=1)
                self.play(
                    FadeIn(input_rect), Write(input_label),
                    FadeIn(output_rect), Write(output_label),
                    run_time=1
                )
                # Narration: "Instead of one giant generalist..."
                # Show the breakdown
                self.play(
                    FadeIn(shared_experts),
                    FadeIn(shared_title),
                    FadeIn(routed_experts),
                    FadeIn(routed_title),
                    run_time=2
                )
                # Narration: "Shared Experts (Gold) and Routed Experts (Blue)"
                # Highlight Shared (Pulse)
                self.play(
                    shared_experts.animate.scale(1.1),
                    rate_func=linear,
                    run_time=0.5
                )
                self.play(
                    shared_experts.animate.scale(1/1.1),
                    rate_func=linear,
                    run_time=0.5
                )
                # Highlight Routed (Turn Blue grid)
                self.play(
                    routed_experts.animate.set_color(BLUE_E).set_opacity(0.3),
                    run_time=1
                )
                # 3. Data Flow Animation (The Logic)
                # Define indices for "Top-K" selection (e.g., experts 2, 5, 9)
                active_indices = [2, 5, 9]
                active_routed_nodes = VGroup(*[routed_experts[i] for i in active_indices])
                # Arrows from Input to Shared (Always Active)
                arrows_to_shared = VGroup()
                for expert in shared_experts:
                    arrow = Arrow(
                        start=input_rect.get_top(), 
                        end=expert.get_bottom(), 
                        buff=0.1, 
                        color=GOLD, 
                        stroke_width=3,
                        max_tip_length_to_length_ratio=0.15
                    )
                    arrows_to_shared.add(arrow)
                # Arrows from Input to Selected Routed (Selective)
                arrows_to_routed = VGroup()
                for node in active_routed_nodes:
                    arrow = Arrow(
                        start=input_rect.get_top(), 
                        end=node.get_bottom(), 
                        buff=0.1, 
                        color=TEAL, 
                        stroke_width=3,
                        max_tip_length_to_length_ratio=0.1
                    )
                    arrows_to_routed.add(arrow)
                # Narration: "Flow passes through shared..."
                self.play(Create(arrows_to_shared), run_time=1.5, rate_func=smooth)
                # Pulse Shared Experts to show activation
                self.play(
                    *[expert[0].animate.set_fill(GOLD, opacity=1.0) for expert in shared_experts],
                    run_time=0.5
                )
                # Narration: "...and selects specific routed experts."
                self.play(Create(arrows_to_routed), run_time=1.5, rate_func=smooth)
                # Activate specific routed nodes (Turn Bright Teal)
                self.play(
                    active_routed_nodes.animate.set_color(TEAL).set_fill(TEAL, opacity=0.8).scale(1.2),
                    run_time=0.5
                )
                # 4. Aggregation to Output
                arrows_out = VGroup()
                # From Shared to Output
                for expert in shared_experts:
                    arrow = Line(
                        start=expert.get_top(),
                        end=output_rect.get_bottom(),
                        buff=0.1,
                        color=GOLD
                    ).add_tip(tip_length=0.2)
                    arrows_out.add(arrow)
                # From Active Routed to Output
                for node in active_routed_nodes:
                    arrow = Line(
                        start=node.get_top(),
                        end=output_rect.get_bottom(),
                        buff=0.1,
                        color=TEAL
                    ).add_tip(tip_length=0.2)
                    arrows_out.add(arrow)
                self.play(Create(arrows_out), run_time=1.5, rate_func=smooth)
                # Final Equation Display (The unique formula)
                # h_out = h_shared + sum(h_routed)
                equation = MathTex(
                    r"\mathbf{h}' = \mathbf{u}_{shared} + \sum_{i \in \text{TopK}} w_i \mathbf{u}_{i}",
                    font_size=32
                    # bg_color removed because it is not a valid argument for MathTex
                ).move_to(output_rect.get_center())
                # Transform Output label to Equation
                self.play(
                    ReplacementTransform(output_label, equation),
                    output_rect.animate.set_fill(opacity=0.3, color=BLUE),
                    run_time=1.5
                )
                # Reset routed nodes slightly to show dynamic nature (optional finish)
                self.wait(1.4)
        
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
