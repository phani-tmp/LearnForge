
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 8: The Role of Scaling: Co", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Setup Axes
        axes = Axes(
            x_range=[-8, 8, 1],
            y_range=[0, 1.2, 1],
            x_length=12,
            y_length=6,
            axis_config={"include_tip": True, "color": GREY},
        )
        axes.center()
        # Helper functions (Standard Logic, no classes)
        def sigmoid(x):
            return 1 / (1 + np.exp(-x))
        def sigmoid_derivative(x):
            s = sigmoid(x)
            return s * (1 - s)
        # Create the S-Curve
        s_curve = axes.plot(sigmoid, color=BLUE, stroke_width=4)
        # Visualizing "d" (Dimension counter)
        d_val = ValueTracker(1.0)
        d_text_label = Text("Dimension d: ", font_size=24, color=WHITE).to_corner(UL)
        d_number = DecimalNumber(1, num_decimal_places=0, font_size=24, color=YELLOW)
        d_number.next_to(d_text_label, RIGHT)
        d_number.add_updater(lambda m: m.set_value(d_val.get_value()))
        # Sample Points Setup
        # We generate fixed random base values from a normal distribution logic
        # Hardcoded for reproducibility and visual clarity in the sweet spot vs tails
        base_x_values = np.array([-0.2, 0.1, -0.5, 0.3, 0.0, -0.1, 0.4, -0.3, 1.2, -1.5])
        dots = VGroup()
        tangents = VGroup()
        for base_x in base_x_values:
            # Create Dot
            dot = Circle(radius=0.08, color=YELLOW, fill_opacity=1)
            dots.add(dot)
            # Create Tangent Line
            line = Line(LEFT, RIGHT, length=1.5, color=TEAL, stroke_width=3)
            tangents.add(line)
        # Updater function to handle positions and tangent rotations
        def update_elements(mob):
            # The current scaling factor is sqrt(d)
            # As d increases, the spread (standard deviation) increases
            current_d = d_val.get_value()
            spread = np.sqrt(current_d)
            for i, base_x in enumerate(base_x_values):
                # Calculate current x position based on spread
                curr_x = base_x * spread
                # Clamp x to stay within axes visual range for safety
                curr_x = np.clip(curr_x, -7.5, 7.5)
                # Get coordinates on the curve
                graph_point = axes.coords_to_point(curr_x, sigmoid(curr_x))
                # Update Dot Position
                dots[i].move_to(graph_point)
                # Update Tangent Line
                # Calculate slope angle
                deriv = sigmoid_derivative(curr_x)
                angle = np.arctan(deriv) # simple approx for visual rotation relative to flat
                # Manually constructing the tangent line visual
                # We need the slope in the frame of reference of the screen, 
                # but for this abstract viz, rotating a horizontal line by the derivative factor works visually
                # To make it physically accurate on the screen, we consider the axes scaling
                # Reset line
                tangents[i].put_start_and_end_on(LEFT * 0.75, RIGHT * 0.75)
                # Rotate based on derivative steepness
                # Steeper derivative = more rotation. Flat derivative (0) = 0 rotation.
                # Max derivative is 0.25 at x=0.
                tangents[i].rotate(angle * 2) # Multiplier for visual emphasis
                tangents[i].move_to(graph_point)
                # Color shift: Green if steep (good gradient), Red if flat (vanishing)
                if deriv < 0.05:
                    tangents[i].set_color(RED)
                    tangents[i].set_opacity(0.5)
                else:
                    tangents[i].set_color(GREEN)
                    tangents[i].set_opacity(1.0)
        # Attach updater (using a dummy mobject to drive the group update or just updating scene)
        # Here we attach to the group for simplicity
        dots.add_updater(lambda m: update_elements(m))
        # Labels
        title = Text("Softmax / Sigmoid Saturation", font_size=32).to_edge(UP)
        gradient_text = Text("Vanishing Gradients", font_size=36, color=RED).move_to(UP*2)
        fix_text = Text("Scale by 1/sqrt(d)", font_size=36, color=GREEN).move_to(UP*2)
        # ANIMATION SEQUENCE ---------------------------------------------------------
        # 1. Setup (2s)
        self.add(axes, d_text_label, d_number, title)
        self.play(Create(s_curve), run_time=1.5)
        self.add(dots, tangents) # Add with updater active
        self.wait(0.5)
        # 2. The Problem: Increasing Dimension d (Push to tails) (5s)
        # We animate d from 1 to 64. The points will spread out.
        self.play(
            d_val.animate.set_value(64),
            run_time=5,
            rate_func=linear
        )
        # 3. Highlight the problem (2s)
        self.play(Write(gradient_text), run_time=1)
        self.wait(1)
        # 4. The Solution: Scaling Down (Shrink back to center) (5s)
        # We visually represent dividing the input by sqrt(d).
        # Since our x = base * sqrt(d), dividing by sqrt(d) means returning x to base * 1.
        # So we animate d_val back to 1, effectively compressing the distribution.
        self.play(
            FadeOut(gradient_text),
            FadeIn(fix_text),
            run_time=1
        )
        # Animate the "Shrink"
        self.play(
            d_val.animate.set_value(1),
            run_time=4,
            rate_func=smooth
        )
        # 5. Conclusion (2s)
        self.play(FadeOut(fix_text), run_time=1)
        self.wait(1)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(16.168)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
