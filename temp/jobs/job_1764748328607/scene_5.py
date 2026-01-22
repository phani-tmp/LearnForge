
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 5: Positional Encodings: I", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # 1. Setup Parameters and Objects
        d_model = 8  # Dimensions (columns)
        seq_len = 6  # Sequence length (rows/words)
        box_size = 0.6
        spacing = 0.1
        # Create the initial Embedding Matrix (Generic/Blank)
        embedding_group = VGroup()
        for i in range(seq_len):
            row_group = VGroup()
            for j in range(d_model):
                # Generic embedding vector values represented as neutral blocks
                sq = Square(side_length=box_size)
                sq.set_stroke(width=1, color=WHITE)
                sq.set_fill(BLUE_E, opacity=0.8)
                sq.move_to(np.array([j * (box_size + spacing), -i * (box_size + spacing), 0]))
                row_group.add(sq)
            embedding_group.add(row_group)
        embedding_group.center()
        embedding_group.shift(LEFT * 3)
        # Labels
        emb_label = Text("Word Embeddings", font_size=24).next_to(embedding_group, UP)
        # 2. Create Sinusoidal Curves (Visual representation of frequencies)
        curves_group = VGroup()
        freq_colors = [TEAL, GREEN, YELLOW, RED]
        for j in range(d_model):
            # Create a small sine/cosine wave for each column
            freq = 1.0 / (1.5 ** j) # Exponentially decaying frequency
            # Use simple Line segments to approximate a curve to avoid Text/Graph complexities
            points = []
            for t in np.linspace(0, seq_len, 50):
                val = np.sin(t * freq * 2 * np.pi) if j % 2 == 0 else np.cos(t * freq * 2 * np.pi)
                x = t * (box_size/2) # Scale width
                y = val * 0.5 # Scale height
                points.append([x, y, 0])
            curve = VMobject()
            curve.set_points_smoothly(points)
            curve.set_stroke(color=freq_colors[j % len(freq_colors)], width=2)
            # Position curve above the corresponding column of a hypothetical matrix
            target_x = embedding_group[0][j].get_center()[0] + 6 # Shifted right
            target_y = embedding_group[0][0].get_center()[1] + 1
            curve.move_to([target_x, target_y, 0])
            curve.rotate(-PI/2) # Vertical orientation to match column logic
            curves_group.add(curve)
        # 3. Create Positional Encoding Matrix (The Heatmap)
        pe_group = VGroup()
        for i in range(seq_len):
            row_group = VGroup()
            for j in range(d_model):
                sq = Square(side_length=box_size)
                sq.set_stroke(width=0)
                # Calculate PE value color logic (simulated)
                freq = 1.0 / (10000 ** (j / d_model))
                val = np.sin(i * freq) if j % 2 == 0 else np.cos(i * freq)
                # Map -1 to 1 to a color gradient
                c_val = (val + 1) / 2
                col = interpolate_color(TEAL, YELLOW, c_val)
                sq.set_fill(col, opacity=0.9)
                # Position to the right initially
                sq.move_to(np.array([j * (box_size + spacing) + 6, -i * (box_size + spacing), 0]))
                row_group.add(sq)
            pe_group.add(row_group)
        pe_group.move_to(embedding_group.get_center() + RIGHT * 6)
        pe_label = Text("Positional Encodings", font_size=24).next_to(pe_group, UP)
        # 4. 3D Spiral Elements
        axes = ThreeDAxes(x_range=[-2, 2], y_range=[-2, 2], z_range=[0, 7], x_length=4, y_length=4, z_length=5)
        axes.shift(RIGHT * 2)
        spiral_dots = VGroup()
        spiral_path = VMobject()
        path_points = []
        for i in range(seq_len):
            # Create a dot for each word
            dot = Sphere(radius=0.15)
            dot.set_color(YELLOW)
            # Target position: A Helix/Spiral
            # x = cos(t), y = sin(t), z = t (word position)
            angle = i * 0.8
            target_pos = axes.c2p(np.cos(angle), np.sin(angle), i)
            dot.move_to(target_pos)
            spiral_dots.add(dot)
            path_points.append(target_pos)
        spiral_path.set_points_smoothly(path_points)
        spiral_path.set_stroke(color=WHITE, opacity=0.5)
        # --- ANIMATION SEQUENCE (Total ~17.68s) ---
        # Segment 1: Intro Embeddings (2s)
        self.play(
            FadeIn(embedding_group, lag_ratio=0.1),
            Write(emb_label),
            run_time=2
        )
        # Segment 2: Frequencies to Heatmap (4s)
        self.play(Create(curves_group, lag_ratio=0.1), run_time=2)
        self.play(
            ReplacementTransform(curves_group, pe_group),
            FadeIn(pe_label),
            run_time=2
        )
        # Segment 3: Injection/Addition (3s)
        plus_sign = Text("+", font_size=48).move_to((embedding_group.get_center() + pe_group.get_center()) / 2)
        self.play(FadeIn(plus_sign), run_time=0.5)
        # Move PE onto Embeddings
        self.play(
            pe_group.animate.move_to(embedding_group.get_center()),
            FadeOut(pe_label),
            FadeOut(plus_sign),
            FadeOut(emb_label),
            run_time=1.5
        )
        # visual merge (change colors of embeddings to show they are now "position aware")
        combined_group = VGroup()
        for i in range(seq_len):
            for j in range(d_model):
                # Just taking the PE color to symbolize the dominance of position info for the viz
                target_color = pe_group[i][j].get_fill_color()
                embedding_group[i][j].set_fill(target_color, opacity=1)
        self.remove(pe_group) # Clean up the overlay
        self.play(
            embedding_group.animate.scale(1.1).set_stroke(color=YELLOW, width=2),
            run_time=1
        )
        # Segment 4: The 3D Geometric Progression (8.68s)
        # Prepare for 3D
        self.move_camera(phi=75 * DEGREES, theta=30 * DEGREES, run_time=2)
        # Transform rows of the matrix into 3D points
        # We map the rows of the 2D grid to the dots on the spiral
        transforms = []
        for i in range(seq_len):
            # Group the row
            row = embedding_group[i]
            # Target dot
            dot = spiral_dots[i]
            transforms.append(Transform(row, dot))
        self.play(
            FadeIn(axes),
            *transforms,
            Create(spiral_path),
            run_time=4
        )
        # Final rotation to show structure
        self.begin_ambient_camera_rotation(rate=0.4)
        self.wait(2.68)
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(17.68)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
