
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
        # Header setup
        header = Text("SLO 5: The Mathematics of Posi", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Grid configuration
        rows = 12
        cols = 8  # Even number for sin/cos pairs
        sq_size = 0.5
        spacing = 0.1
        # 1. Create the Matrix (Heatmap)
        # ---------------------------------------------------------
        matrix_group = VGroup()
        squares = []
        # Title text (No LaTeX)
        title = Text("Positional Encoding Matrix", font_size=36, color=BLUE)
        title.to_edge(UP)
        self.play(Write(title), run_time=1)
        # Generate grid
        for r in range(rows):
            row_squares = []
            for c in range(cols):
                sq = Square(side_length=sq_size)
                sq.set_stroke(width=1, color=WHITE) # Compliance: GRAY -> WHITE
                # Calculate PE value to determine color
                # Logic: angle = pos / (10000 ** (2 * (c // 2) / cols))
                freq_idx = c // 2
                freq = 1.0 / (10.0 ** (freq_idx)) 
                val = np.sin(r * freq + (np.pi/2 if c % 2 == 1 else 0))
                # Map sine value (-1 to 1) to Gradient
                # Compliance: BLACK -> BLUE, WHITE -> WHITE
                norm_val = (val + 1) / 2
                fill_col = interpolate_color(BLUE, WHITE, norm_val)
                sq.set_fill(fill_col, opacity=1)
                sq.move_to(np.array([c * (sq_size + spacing), -r * (sq_size + spacing), 0]))
                matrix_group.add(sq)
                row_squares.append(sq)
            squares.append(row_squares)
        matrix_group.center()
        self.play(FadeIn(matrix_group, lag_ratio=0.05), run_time=3)
        # 2. Sliding Bracket (The Signature)
        # ---------------------------------------------------------
        # Create a glowing bracket around the first row
        row_y = squares[0][0].get_y()
        bracket_rect = Rectangle(
            width=cols * (sq_size + spacing) + 0.2,
            height=sq_size + 0.2
        )
        bracket_rect.set_stroke(YELLOW, width=4)
        bracket_rect.move_to(np.array([matrix_group.get_center()[0], row_y, 0]))
        label = Text("Unique Position Vector", font_size=24, color=YELLOW)
        label.next_to(bracket_rect, RIGHT)
        self.play(
            Create(bracket_rect),
            Write(label),
            run_time=1.5
        )
        # Slide down to show variation
        target_row_index = 6
        target_y = squares[target_row_index][0].get_y()
        # FIX: Replaced match_y(np.array) with set_y(float) to fix AttributeError
        self.play(
            bracket_rect.animate.move_to(np.array([matrix_group.get_center()[0], target_y, 0])),
            label.animate.set_y(target_y),
            run_time=2.5,
            rate_func=smooth
        )
        # 3. Transition to Phasors (Complex Plane)
        # ---------------------------------------------------------
        # Fade out everything except the highlighted row's logic
        things_to_fade = VGroup(title, label)
        for r in range(rows):
            if r != target_row_index:
                for c in range(cols):
                    things_to_fade.add(squares[r][c])
        self.play(FadeOut(things_to_fade), run_time=1)
        # Create Phasors
        phasors = VGroup()
        num_phasors = cols // 2
        phasor_spacing = 2.5
        for i in range(num_phasors):
            # Circle
            circle = Circle(radius=0.8, color=GREEN) # Compliance: TEAL -> GREEN
            circle.set_fill(opacity=0)
            # Axes
            axes = Axes(
                x_range=[-1, 1], y_range=[-1, 1],
                x_length=1.6, y_length=1.6,
                tips=False, axis_config={"include_numbers": False}
            )
            axes.set_color(WHITE) # Compliance: Ensure axes are WHITE
            axes.set_opacity(0.3)
            # The rotating vector (Line)
            freq_scale = 1.0 / (4.0 ** i) 
            angle = target_row_index * freq_scale * 2 * np.pi
            vector = Line(start=circle.get_center(), end=circle.point_at_angle(angle), color=YELLOW)
            vector.add_tip(tip_length=0.15)
            # Grouping
            phasor = VGroup(axes, circle, vector)
            phasor.move_to(np.array([(i - (num_phasors-1)/2) * phasor_spacing, 0, 0]))
            phasors.add(phasor)
            # Transform squares to circle
            s1 = squares[target_row_index][2*i]
            s2 = squares[target_row_index][2*i+1]
            self.play(
                ReplacementTransform(s1, circle),
                ReplacementTransform(s2, vector),
                FadeIn(axes),
                run_time=0.5
            )
        # 4. Animate Rotation (Showing Relative Distance)
        # ---------------------------------------------------------
        speeds = [5, 2, 0.8, 0.2] # Rad/s
        for i in range(num_phasors):
            vec = phasors[i][2]
            # Use a closure to capture speed
            vec.add_updater(lambda m, dt, s=speeds[i]: m.rotate(s * dt, about_point=m.get_start()))
        # Label
        phasor_text = Text("Relative Positions encoded as Rotation", font_size=32, color=GREEN) # Compliance: TEAL -> GREEN
        phasor_text.to_edge(UP)
        self.play(Write(phasor_text))
        self.wait(4.36)
        # Cleanup updaters
        for i in range(num_phasors):
            phasors[i][2].clear_updaters()
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(16.36)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
