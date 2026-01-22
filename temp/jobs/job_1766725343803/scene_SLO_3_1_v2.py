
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
                # Scene 3: Innovative Routing: The Auxiliary-Loss-Free Load Balancing Strategy - Part 1
                # Setup the 3D Camera
                self.set_camera_orientation(phi=70 * DEGREES, theta=-30 * DEGREES)
                self.begin_ambient_camera_rotation(rate=0.05)
                # 1. Create the Central Router
                router_geo = Sphere(radius=0.6, resolution=(15, 15)).set_color(BLUE).set_opacity(0.8)
                router_geo.move_to(ORIGIN)
                router_label = MathTex(r"\text{Router}").scale(0.5).next_to(router_geo, UP)
                # Rotate label to face camera roughly
                router_label.rotate(90 * DEGREES, axis=RIGHT).rotate(30 * DEGREES, axis=OUT)
                # 2. Create the "Massive Team" of Experts (Background Grid)
                experts = VGroup()
                expert_rows = 5
                expert_cols = 6
                # Create a curved wall of experts
                for i in range(expert_rows):
                    for j in range(expert_cols):
                        # Position in a grid, pushed back in Y/Z
                        x_pos = (j - expert_cols / 2) * 1.5
                        y_pos = 3 + (i * 0.5) # Further away
                        z_pos = (i - expert_rows / 2) * 1.5
                        expert = Sphere(radius=0.3, resolution=(10, 10))
                        expert.set_color(GREY).set_opacity(0.5)
                        expert.move_to([x_pos, y_pos, z_pos])
                        experts.add(expert)
                # Identify the "Popular" experts (indices that will get overloaded)
                popular_indices = [14, 15, 20] 
                popular_experts = VGroup(*[experts[k] for k in popular_indices])
                # 3. Visualization: Routing Equation
                formula = MathTex(r"g(x) = \sum_{i} p_i(x) E_i(x)")
                formula.scale(0.7).to_corner(UL).set_color(WHITE)
                self.add_fixed_in_frame_mobjects(formula)
                # Animation Sequence Starts
                self.play(
                    Create(router_geo),
                    FadeIn(experts),
                    Write(router_label),
                    run_time=2.5,
                    rate_func=smooth
                )
                # 4. The Token Stream (Simulating Routing)
                # We will send many tokens to the popular experts, few to others.
                tokens = VGroup()
                move_animations = []
                # Create a batch of tokens
                for t in range(25):
                    # FIXED: Removed .set_glow_factor(1.5) as it is not an attribute of Sphere in standard Manim
                    token = Sphere(radius=0.1).set_color(YELLOW)
                    token.move_to(router_geo.get_center())
                    tokens.add(token)
                    # Decide target: 90% chance to go to a "Popular" expert
                    if t % 10 < 9: 
                        target = popular_experts[t % len(popular_indices)]
                    else:
                        # Random other expert
                        target = experts[t % len(experts)]
                    # We animate the move
                    move_anim = token.animate(rate_func=linear, run_time=1.5).move_to(target.get_center())
                    move_animations.append(move_anim)
                # Play the flow of tokens
                # We use LaggedStart to create a stream effect
                self.play(
                    LaggedStart(*move_animations, lag_ratio=0.1),
                    run_time=6.0
                )
                # 5. Routing Collapse Visualization
                # The popular experts turn RED and pulse/shake
                collapse_text = MathTex(r"\text{Routing Collapse}").set_color(RED).scale(1.2)
                collapse_text.to_corner(DL)
                self.add_fixed_in_frame_mobjects(collapse_text)
                # Define overload animation
                overload_anims = []
                for exp in popular_experts:
                    # Make them red, bigger, and slightly transparent to show 'heat'
                    overload_anims.append(
                        exp.animate.set_color(RED).scale(1.5).set_opacity(0.9)
                    )
                # The idle experts fade slightly
                idle_anims = [experts.animate.set_opacity(0.2)]
                self.play(
                    *overload_anims,
                    *idle_anims,
                    Write(collapse_text),
                    run_time=3.0,
                    rate_func=smooth
                )
                # 6. "Shaking" effect for overloaded nodes (Looping wiggle simulation)
                # Since Wiggle is 2D, we simulate 3D shake by small movements
                for i in range(3): # 3 shakes
                    # Determine shift vector for this iteration
                    val = 0.1 if i % 2 == 0 else -0.1
                    shift_vec = [val, 0, val]
                    shake_anims = []
                    for exp in popular_experts:
                        shake_anims.append(exp.animate(run_time=0.1).shift(shift_vec))
                    self.play(*shake_anims)
                    # FIXED: Move back to original position to prevent drift
                    # The original code used move_to(exp.get_center()) which is a no-op after the shift
                    reset_anims = []
                    for exp in popular_experts:
                        reset_anims.append(exp.animate(run_time=0.1).shift([-x for x in shift_vec]))
                    self.play(*reset_anims)
                    # Pulse
                    self.play(
                        popular_experts.animate(run_time=0.5).scale(1.1),
                    )
                    self.play(
                        popular_experts.animate(run_time=0.5).scale(1/1.1),
                    )
                # 7. Final Hold showing the disparity
                # Add a label pointing to idle nodes
                idle_label = MathTex(r"\text{Idle Experts}").scale(0.6).set_color(GREY)
                idle_label.next_to(experts[0], LEFT)
                idle_label.rotate(90 * DEGREES, axis=RIGHT).rotate(30 * DEGREES, axis=OUT)
                self.play(
                    FadeIn(idle_label),
                    FadeOut(tokens), # Cleanup tokens to reduce clutter
                    run_time=2.0
                )
                self.wait(4) # Hold for narration to finish
        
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
