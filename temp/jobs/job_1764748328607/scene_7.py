
from manim import *
import numpy as np

class MyScene(Scene):
    def construct(self):
        # Header setup
        header = Text("SLO 7: Scaled Dot-Product Atte", font_size=24, color=GRAY_C)
        header.to_corner(UL, buff=0.5)
        self.add(header)
        
        # Main Content
        # Helper function to create matrix visualizations (Grid of squares with numbers)
        def create_matrix(rows, cols, color, label_text, position, val_range=(0, 9), float_vals=False):
            group = VGroup()
            grid = VGroup()
            numbers = VGroup()
            # Label
            label = Text(label_text, font_size=36, color=color)
            label.move_to(position + UP * (rows * 0.3 + 0.5))
            group.add(label)
            for i in range(rows):
                for j in range(cols):
                    # Cell background
                    sq = Square(side_length=0.6)
                    sq.set_stroke(color, width=2)
                    sq.set_fill(color, opacity=0.1)
                    sq.move_to(position + np.array([j * 0.6 - (cols-1)*0.3, -(i * 0.6 - (rows-1)*0.3), 0]))
                    # Value
                    if float_vals:
                        val = round(random.random(), 2)
                        txt_str = f"{val:.1f}"
                    else:
                        val = random.randint(val_range[0], val_range[1])
                        txt_str = str(val)
                    num = Text(txt_str, font_size=20, color=WHITE)
                    num.move_to(sq.get_center())
                    grid.add(sq)
                    numbers.add(num)
            group.add(grid, numbers)
            return group, grid, numbers
        # 1. Setup Matrices (Q: 4x3, K_T: 3x4)
        # Coordinates
        pos_q = LEFT * 4
        pos_k = LEFT * 1 + UP * 2.5
        pos_scores = LEFT * 1
        # Create Q (Blue)
        q_group, q_grid, q_nums = create_matrix(4, 3, BLUE, "Q", pos_q, (1, 5))
        # Create K Transposed (Teal) - 3x4
        k_group, k_grid, k_nums = create_matrix(3, 4, TEAL, "K Transposed", pos_k, (1, 5))
        # Create Raw Scores (Yellow) - 4x4 (Result of Q x K^T)
        # Initially empty or faint
        scores_group, scores_grid, scores_nums = create_matrix(4, 4, YELLOW, "Scores", pos_scores, (8, 20))
        # 2. Animation Phase 1: Matrix Multiplication (approx 4s)
        self.play(
            FadeIn(q_group, shift=RIGHT),
            FadeIn(k_group, shift=DOWN),
            run_time=1.5
        )
        # Visualize Dot Product logic briefly
        lines = VGroup()
        for r in range(4): # 4 rows of Q
            start = q_grid[r*3 + 2].get_right() # End of Q row
            end = scores_grid[r*4].get_left()   # Start of Score row
            l = Line(start, end, stroke_width=2, color=GREY)
            lines.add(l)
        self.play(
            Create(scores_grid),
            Create(lines),
            run_time=1.0
        )
        self.play(
            Write(scores_nums),
            FadeOut(lines),
            run_time=1.5
        )
        # 3. Animation Phase 2: Scaling (approx 3s)
        # Show scaling factor Text
        scale_text = Text("Scale by 1 / sqrt(d)", font_size=24, color=YELLOW)
        scale_text.next_to(scores_group, UP, buff=0.1)
        self.play(Write(scale_text), run_time=1.0)
        # Shrink numbers
        new_nums = VGroup()
        for i, old_num in enumerate(scores_nums):
            # Fake logic: just make numbers smaller (0-3 range)
            val = round(random.uniform(-2, 2), 1)
            new_num = Text(str(val), font_size=20, color=YELLOW_B)
            new_num.move_to(old_num.get_center())
            new_nums.add(new_num)
        self.play(
            Transform(scores_nums, new_nums),
            run_time=2.0
        )
        self.remove(scale_text) # Clean up text
        # 4. Animation Phase 3: Softmax (Histograms) (approx 4s)
        # Transform rows of numbers into rows of probability bars
        bars_group = VGroup()
        probs_nums = VGroup()
        for r in range(4): # 4 rows
            row_sum = 0
            row_vals = []
            # Generate random softmax-ish distribution
            raw = [random.uniform(0.1, 1.0) for _ in range(4)]
            total = sum(raw)
            norm = [x/total for x in raw]
            for c in range(4):
                idx = r * 4 + c
                cell_center = scores_grid[idx].get_center()
                prob = norm[c]
                # Create Bar
                bar_height = 0.5 * prob * 3 # Scale for visibility
                bar = Rectangle(width=0.4, height=bar_height, color=RED, fill_opacity=0.8)
                bar.move_to(cell_center + DOWN * (0.25 - bar_height/2)) # Align bottom
                bars_group.add(bar)
                # Tiny text label (optional, maybe too cluttered, let's skip text for visual clarity of bars)
        self.play(
            FadeOut(scores_nums),
            FadeIn(bars_group),
            scores_grid.animate.set_stroke(opacity=0.3), # Fade grid lines slightly
            run_time=2.0
        )
        softmax_label = Text("Softmax", font_size=24, color=RED)
        softmax_label.move_to(scale_text.get_center())
        self.play(FadeIn(softmax_label, scale=0.5), run_time=1.0)
        self.wait(1)
        # 5. Animation Phase 4: Weighted Sum with V (approx 5s)
        # Pan camera to make room for V and Output
        self.play(
            self.camera.frame.animate.shift(RIGHT * 3),
            FadeOut(q_group), # Remove Q to clear clutter
            FadeOut(k_group), # Remove K to clear clutter
            run_time=1.5
        )
        # Create V Matrix (Green) - 4x3
        pos_v = RIGHT * 2.5
        v_group, v_grid, v_nums = create_matrix(4, 3, GREEN, "V", pos_v, (1, 9))
        # Create Output Matrix (Purple/White) - 4x3
        pos_out = RIGHT * 6
        out_group, out_grid, out_nums = create_matrix(4, 3, PURPLE, "Output", pos_out, (0,0), float_vals=True)
        self.play(FadeIn(v_group), run_time=1.0)
        # Visualizing the weighted sum
        # Arrows from Softmax rows -> V rows -> Output rows
        arrows = VGroup()
        for r in range(4):
            start = scores_grid[r*4 + 3].get_right()
            mid = v_grid[r*3].get_left()
            end = out_grid[r*3].get_left()
            # Arrow to V
            a1 = Arrow(start, mid, buff=0.1, color=RED, max_stroke_width_to_length_ratio=5)
            # Arrow to Output
            a2 = Arrow(v_grid[r*3 + 2].get_right(), end, buff=0.1, color=PURPLE, max_stroke_width_to_length_ratio=5)
            arrows.add(a1, a2)
        self.play(
            Create(out_grid),
            FadeIn(arrows),
            run_time=1.5
        )
        # Final reveal of numbers
        self.play(
            Write(out_nums),
            bars_group.animate.set_opacity(0.5),
            v_group.animate.set_opacity(0.5),
            run_time=1.0
        )
        
        # Dynamic Duration Hold
        # We wait for the specific audio duration passed by the engine
        self.wait(16.264)
        
        # Transition
        self.play(
            *[FadeOut(mob) for mob in self.mobjects if mob != header]
        )
