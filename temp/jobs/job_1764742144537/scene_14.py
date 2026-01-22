
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 14: Preserving Auto-regres", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Scene: Preserving Auto-regression: Masked Multi-Head Attention
        # Concept: Visualizing the attention mask matrix where upper triangular values (future tokens) are set to -infinity.
        # 1. Setup Groups
        grid_group = VGroup()
        valid_squares = VGroup()
        future_squares = VGroup()
        mask_labels = VGroup()
        labels = VGroup()
        # 2. Configuration
        n = 5  # 5x5 Matrix representing 5 tokens
        size = 0.8  # Size of each cell
        # 3. Build the Grid
        for i in range(n):  # Rows: Queries (Current Position)
            for j in range(n):  # Cols: Keys (Context Position)
                # Create cell
                square = Square(side_length=size)
                square.set_stroke(WHITE, width=1)
                # Position: Center the grid
                square.move_to(RIGHT * (j - (n-1)/2) * size + DOWN * (i - (n-1)/2) * size)
                if j > i:
                    # Upper Triangle (Future) - Initially transparent or light color
                    square.set_fill(RED_E, opacity=0.2)
                    future_squares.add(square)
                    # Create "-inf" text for later
                    inf_text = Text("-inf", font_size=14, color=GRAY_A)
                    inf_text.move_to(square.get_center())
                    mask_labels.add(inf_text)
                else:
                    # Lower Triangle (Past/Present) - Valid
                    square.set_fill(BLUE_E, opacity=0.6)
                    valid_squares.add(square)
                grid_group.add(square)
        # 4. Create Axis Labels
        for k in range(n):
            # Row Labels (Query)
            r_lbl = Text(f"t{k+1}", font_size=20)
            r_lbl.next_to(grid_group[k*n], LEFT, buff=0.2)
            labels.add(r_lbl)
            # Column Labels (Key)
            c_lbl = Text(f"t{k+1}", font_size=20)
            c_lbl.next_to(grid_group[k], UP, buff=0.2)
            labels.add(c_lbl)
        # 5. Title
        title = Text("Masked Self-Attention", font_size=36, color=TEAL).to_edge(UP)
        subtitle = Text("Preserving Auto-regression", font_size=24, color=WHITE).next_to(title, DOWN)
        # --- ANIMATION SEQUENCE ---
        # Step 1: Show Grid and Labels
        self.play(
            FadeIn(title),
            FadeIn(subtitle),
            Create(grid_group),
            Write(labels),
            run_time=2
        )
        # Step 2: Highlight the "Future" (Illegal connections)
        # Pulse the upper triangle red to show it is invalid
        self.play(
            future_squares.animate.set_fill(RED, opacity=0.8),
            run_time=1
        )
        # Step 3: Apply the Mask
        # Turn future squares dark (representing masking/negative infinity)
        self.play(
            future_squares.animate.set_fill(BLACK, opacity=0.9).set_stroke(GRAY, width=0.5),
            FadeIn(mask_labels),
            run_time=1.5
        )
        # Step 4: Final Annotation
        explanation = Text("Future tokens masked to -infinity", font_size=24, color=YELLOW)
        explanation.next_to(grid_group, DOWN, buff=0.5)
        self.play(Write(explanation), run_time=1.5)
        self.wait(2)
        
        # Transition
        self.wait(1)
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
