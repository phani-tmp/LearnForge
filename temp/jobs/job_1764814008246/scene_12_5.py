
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

class MyScene(MovingCameraScene):
    def construct(self):
        # NO HEADER - Handled by UI
        
        # Main Content
        # Setup: Define helper to create layer stacks
        def create_stack(color_hex):
            stack = VGroup()
            for _ in range(12):
                # Create thin rectangles to represent layers
                layer = Rectangle(
                    width=2.5, 
                    height=0.4, 
                    color=color_hex, 
                    fill_opacity=0.3, 
                    stroke_width=2
                )
                stack.add(layer)
            # Arrange vertically with small gaps
            stack.arrange(UP, buff=0.1)
            return stack
        # 1. Initialize Objects
        # Left Stack (With Norm): Teal/Green theme
        left_stack = create_stack(TEAL)
        # Right Stack (Without Norm): Grey/Red theme
        right_stack = create_stack(GREY)
        # Initial State: Left stack is zoomed in (scaled up) and centered
        left_stack.scale(2.5).move_to(ORIGIN)
        # Labels
        label_left = Text("With Add & Norm", font_size=24, color=TEAL)
        label_right = Text("Without Add & Norm", font_size=24, color=RED)
        # 2. Animation: Zoom Out (Simulating seeing the full depth)
        # Scale down to normal size and move to the left
        self.play(
            left_stack.animate.scale(0.4).move_to(LEFT * 3.5),
            run_time=2.5,
            rate_func=smooth
        )
        # Position Right Stack and Labels
        right_stack.match_height(left_stack)
        right_stack.move_to(RIGHT * 3.5)
        label_left.next_to(left_stack, DOWN)
        label_right.next_to(right_stack, DOWN)
        # Reveal the comparison setup
        self.play(
            FadeIn(right_stack),
            Write(label_left),
            Write(label_right),
            run_time=1.5
        )
        # 3. Signal Propagation Animation
        # Create signals (activations) starting at the bottom
        sig_left = Dot(radius=0.15, color=YELLOW)
        sig_left.move_to(left_stack[0].get_center())
        sig_right = Dot(radius=0.15, color=YELLOW)
        sig_right.move_to(right_stack[0].get_center())
        self.add(sig_left, sig_right)
        # Define travel paths
        left_end_point = left_stack[-1].get_center()
        right_start_point = right_stack[0].get_center()
        right_end_point = right_stack[-1].get_center()
        # Use a ValueTracker to control the chaotic behavior of the right signal
        chaos_tracker = ValueTracker(0)
        def update_chaotic_signal(mob):
            alpha = chaos_tracker.get_value()
            # Linear movement up the stack
            target_pos = interpolate(right_start_point, right_end_point, alpha)
            mob.move_to(target_pos)
            # Exponential growth (Exploding Gradients)
            # Scale factor grows from 1 to 8
            scale_factor = 1 + 7 * (alpha ** 2)
            mob.set_width(0.3 * scale_factor) # 0.3 is base diameter
            # Color shift: Yellow -> Red
            mob.set_color(interpolate_color(YELLOW, RED, alpha))
            # Add noise/jitter to simulate instability
            if alpha > 0.2:
                noise = np.random.uniform(-0.15, 0.15, 3) * alpha
                noise[2] = 0 # Keep Z-axis flat
                mob.shift(noise)
        sig_right.add_updater(update_chaotic_signal)
        # Animate both signals
        # Left: Smooth and stable
        # Right: Controlled by chaos_tracker
        self.play(
            sig_left.animate.move_to(left_end_point),
            chaos_tracker.animate.set_value(1),
            run_time=6.0,
            rate_func=linear
        )
        sig_right.remove_updater(update_chaotic_signal)
        # 4. Conclusion & Text Overlay
        final_text = Text("Stable Training Dynamics", font_size=40, color=WHITE)
        final_text.to_edge(UP)
        # Emphasize the stable result on the left
        self.play(
            Write(final_text),
            sig_left.animate.set_color(GREEN).scale(1.5),
            Flash(sig_left, color=GREEN, line_length=0.2),
            run_time=2.0
        )
        # 5. Hold for Narration
        self.wait(3.0)
        
        # Smart Duration Hold
        # Calculates exactly how much time is left to match audio
        current_time = self.renderer.time
        audio_duration = 15.164
        remaining_time = max(0, audio_duration - current_time)
        
        if remaining_time > 0:
            self.wait(remaining_time)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects]
        )
